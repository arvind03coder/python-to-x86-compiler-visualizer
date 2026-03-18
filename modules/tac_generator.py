def generate_tac(parsed):
    tac = []
    temp_count = 1
    label_count = 1

    for stmt in parsed:
        raw = stmt["raw"]

        if stmt["type"] == "assignment":
            lhs, rhs = [x.strip() for x in raw.split("=")]

            # Simple constant or expression
            if "+" in rhs:
                a, b = [x.strip() for x in rhs.split("+")]
                t = f"t{temp_count}"
                tac.append(f"{t} = {a} + {b}")
                tac.append(f"{lhs} = {t}")
                temp_count += 1
            elif "*" in rhs:
                a, b = [x.strip() for x in rhs.split("*")]
                t = f"t{temp_count}"
                tac.append(f"{t} = {a} * {b}")
                tac.append(f"{lhs} = {t}")
                temp_count += 1
            else:
                tac.append(f"{lhs} = {rhs}")

        elif stmt["type"] == "if":
            condition = raw[3:].replace(":", "").strip()
            t = f"t{temp_count}"
            label = f"L{label_count}"
            tac.append(f"{t} = {condition}")
            tac.append(f"if {t} == false goto {label}")
            temp_count += 1
            label_count += 1

    # close labels (simple demo)
    for i in range(1, label_count):
        tac.append(f"L{i}:")

    return tac