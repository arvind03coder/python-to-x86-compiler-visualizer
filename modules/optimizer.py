import re

def optimize_tac(tac):
    optimized = []
    log = []

    for line in tac:
        match = re.match(r"(t\d+)\s*=\s*(\d+)\s*([\+\-\*/])\s*(\d+)", line)
        if match:
            temp, a, op, b = match.groups()
            a, b = int(a), int(b)

            if op == "+":
                result = a + b
            elif op == "-":
                result = a - b
            elif op == "*":
                result = a * b
            elif op == "/":
                result = a // b if b != 0 else 0

            optimized.append(f"{temp} = {result}")
            log.append(f"Constant Folding applied: {line} -> {temp} = {result}")
        else:
            optimized.append(line)

    return optimized, log