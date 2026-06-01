import re

def tokenise(expression: str) -> list:
    token_re = r'\d+\.?\d*|[+\-*/^()]'
    tokens = re.findall(token_re, expression.replace(' ', ''))
    if not tokens:
        raise ValueError("No valid tokens found in expression")
    return tokens