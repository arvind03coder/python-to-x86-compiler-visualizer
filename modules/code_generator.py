def generate_x86(tac):
    assembly = []
    reg_map = {}
    registers = ["EAX", "EBX", "ECX", "EDX"]
    reg_index = 0

    def get_reg(temp):
        nonlocal reg_index
        if temp not in reg_map:
            reg_map[temp] = registers[reg_index % len(registers)]
            reg_index += 1
        return reg_map[temp]

    for line in tac:
        line = line.strip()

        if line.endswith(":"):
            assembly.append(line)
            continue

        if line.startswith("if "):
            # Example: if t1 == false goto L1
            parts = line.split()
            temp = parts[1]
            label = parts[-1]
            reg = get_reg(temp)
            assembly.append(f"CMP {reg}, 0")
            assembly.append(f"JE {label}")
            continue

        if "=" in line:
            lhs, rhs = [x.strip() for x in line.split("=")]

            if "+" in rhs:
                a, b = [x.strip() for x in rhs.split("+")]
                reg = get_reg(lhs)
                assembly.append(f"MOV {reg}, {a}")
                assembly.append(f"ADD {reg}, {b}")

            elif "*" in rhs:
                a, b = [x.strip() for x in rhs.split("*")]
                reg = get_reg(lhs)
                assembly.append(f"MOV {reg}, {a}")
                assembly.append(f"IMUL {reg}, {b}")

            elif "-" in rhs:
                a, b = [x.strip() for x in rhs.split("-")]
                reg = get_reg(lhs)
                assembly.append(f"MOV {reg}, {a}")
                assembly.append(f"SUB {reg}, {b}")

            else:
                # Simple assignment
                if lhs.startswith("t"):
                    reg = get_reg(lhs)
                    assembly.append(f"MOV {reg}, {rhs}")
                else:
                    # assign variable from temp or constant
                    if rhs.startswith("t"):
                        reg = get_reg(rhs)
                        assembly.append(f"MOV {lhs}, {reg}")
                    else:
                        assembly.append(f"MOV {lhs}, {rhs}")

    return assembly