import re

KEYWORDS = {"if", "else", "while", "for", "print", "return"}
ARITHMETIC_OPS = {"+", "-", "*", "/", "%"}
RELATIONAL_OPS = {"==", "!=", "<", ">", "<=", ">="}
ASSIGNMENT_OPS = {"="}
SEPARATORS = {";", ",", "(", ")", "{", "}", ":"}

def classify_token(token):
    if token in KEYWORDS:
        return "Keyword"
    elif token in ARITHMETIC_OPS:
        return "Arithmetic Operator"
    elif token in RELATIONAL_OPS:
        return "Relational Operator"
    elif token in ASSIGNMENT_OPS:
        return "Assignment Operator"
    elif token in SEPARATORS:
        return "Separator"
    elif re.fullmatch(r'\d+', token):
        return "Integer Constant"
    elif re.fullmatch(r'\d+\.\d+', token):
        return "Float Constant"
    elif re.fullmatch(r'[a-zA-Z_][a-zA-Z0-9_]*', token):
        return "Identifier / Variable"
    else:
        return "Unknown Token"

def tokenize(code):
    token_pattern = r'==|!=|<=|>=|\d+\.\d+|\d+|[a-zA-Z_][a-zA-Z0-9_]*|[+\-*/%=<>(){};,:]'
    raw_tokens = re.findall(token_pattern, code)

    result = []
    for tok in raw_tokens:
        result.append(f"{tok} -> {classify_token(tok)}")

    return result