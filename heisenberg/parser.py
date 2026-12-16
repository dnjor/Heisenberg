from lexer import tokenize


def parse(tokens):
    if not tokens:
        raise SyntaxError("Unexpected end of input")
    token = tokens.pop(0)
    if token == "(":
        expr = []
        while tokens and tokens[0] != ")":
            expr.append(parse(tokens))
        if not tokens:
            raise SyntaxError("Missing )")
        tokens.pop(0)  # remove ")"
        return expr
    if token == ")":
        raise SyntaxError("Unexpected )")
    return atom(token)


def atom(token):
    try:
        return int(token)
    except ValueError:
        try:
            return float(token)
        except ValueError:
            return token


if __name__ == "__main__":
    print(parse(tokenize("(+ 1 (* 2 3))")))
