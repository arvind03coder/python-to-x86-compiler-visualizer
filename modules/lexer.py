import re

def tokenize(code):
    token_spec = [
        ("NUMBER", r"\b\d+\b"),
        ("IF", r"\bif\b"),
        ("WHILE", r"\bwhile\b"),
        ("IDENTIFIER", r"\b[a-zA-Z_][a-zA-Z0-9_]*\b"),
        ("OP", r"[+\-*/><=]+"),
        ("COLON", r":"),
        ("NEWLINE", r"\n"),
        ("SKIP", r"[ \t]+"),
    ]

    tokens = []
    for line in code.splitlines():
        for part in line.strip().split():
            tokens.append(part)

    return tokens