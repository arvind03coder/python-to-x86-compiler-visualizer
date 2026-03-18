def parse_code(code):
    parsed = []
    lines = code.splitlines()

    for line in lines:
        stripped = line.strip()

        if stripped.startswith("if "):
            parsed.append({"type": "if", "raw": stripped})
        elif stripped.startswith("while "):
            parsed.append({"type": "while", "raw": stripped})
        elif "=" in stripped:
            parsed.append({"type": "assignment", "raw": stripped})
        else:
            parsed.append({"type": "unknown", "raw": stripped})

    return parsed