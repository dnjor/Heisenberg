from functools import reduce
import operator as op

from lexer import tokenize, normalize
from parser import parse

# الكلمات المحجوزة (بعد إزالة التشكيل)
DEFINE = normalize("عرّف")
IF = "إذا"
LAMBDA = "دالة"

global_env = {
    "جمع": lambda *a: reduce(op.add, a),
    "ضرب": lambda *a: reduce(op.mul, a),
    "طرح": op.sub,
    "قسمة": op.truediv,
    "أصغر": op.lt,
    "أكبر": op.gt,
    "يساوي": op.eq,
    "اطبع": lambda *a: print(*a),
}


def evaluate(x, env=global_env):
    # اسم: ابحث عنه
    if isinstance(x, str):
        if x not in env:
            raise NameError(f"اسم غير معرّف: {x}")
        return env[x]
    # رقم: يرجع كما هو
    if not isinstance(x, list):
        return x
    # الصيغ الخاصة
    if x[0] == IF:
        _, test, then, other = x
        return evaluate(then if evaluate(test, env) else other, env)
    if x[0] == DEFINE:
        _, name, value = x
        env[name] = evaluate(value, env)
        return None
    if x[0] == LAMBDA:
        _, params, body = x
        return lambda *args: evaluate(body, {**env, **dict(zip(params, args))})
    # استدعاء دالة
    fn = evaluate(x[0], env)
    args = [evaluate(a, env) for a in x[1:]]
    return fn(*args)


def run(source):
    return evaluate(parse(tokenize(source)))


def run_program(source):
    tokens = tokenize(source)
    result = None
    while tokens:
        result = evaluate(parse(tokens))
    return result
