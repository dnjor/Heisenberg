import operator as op

from lexer import tokenize
from parser import parse

from functools import reduce

global_env = {
    "+": lambda *args: reduce(op.add, args),
    "*": lambda *args: reduce(op.mul, args),
    "-": op.sub,
    "/": op.truediv,
    "<": op.lt,
    ">": op.gt,
    "=": op.eq,
}


def evaluate(x, env=global_env):
    # Name: look it up
    if isinstance(x, str):
        if x not in env:
            raise NameError(f"Undefined: {x}")
        return env[x]
    # Number: evaluates to itself
    if not isinstance(x, list):
        return x
    # Special forms
    if x[0] == "if":
        _, test, then, other = x
        return evaluate(then if evaluate(test, env) else other, env)
    if x[0] == "define":
        _, name, value = x
        env[name] = evaluate(value, env)
        return None
    if x[0] == "lambda":
        _, params, body = x
        return lambda *args: evaluate(body, {**env, **dict(zip(params, args))})
    # Function call
    fn = evaluate(x[0], env)
    args = [evaluate(a, env) for a in x[1:]]
    return fn(*args)


def run(source):
    return evaluate(parse(tokenize(source)))


if __name__ == "__main__":
    print(run("(+ 2 2 4 (* 5 3 100))"))
    run("(define x 10)")
    print(run("(if (> x 5) 1 0)"))
    run("(define square (lambda (n) (* n n)))")
    print(run("(square 5)"))
    run("(define fact (lambda (n) (if (< n 2) 1 (* n (fact (- n 1))))))")
    print(run("(fact 5)"))
