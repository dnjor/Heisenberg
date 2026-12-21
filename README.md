# Heisenberg

A small programming language with Arabic keywords, written in Python. It uses a Lisp-style syntax and has no dependencies outside the standard library.

## Example

```
؛ factorial
(عرّف مضروب (دالة (ن)
  (إذا (أصغر ن ٢) ١ (ضرب ن (مضروب (طرح ن ١))))))
(اطبع (مضروب ٥))
```

Output: `120`

## Run it

You need Python 3.

```
git clone https://github.com/dnjor/Heisenberg.git
cd Heisenberg
python heisenberg/main.py heisenberg/مثال.ھ
```

Source files must end in `.ھ`.

## Language

| Word | Meaning |
|---|---|
| `عرّف` | define a variable or function |
| `دالة` | create a function |
| `إذا` | if / else |
| `اطبع` | print |
| `جمع` `طرح` `ضرب` `قسمة` | add, subtract, multiply, divide |
| `أصغر` `أكبر` `يساوي` | less than, greater than, equal |

- Comments start with `؛` or `;`.
- Arabic digits (`٥`) and Western digits (`5`) both work.
- Diacritics are ignored, so `عرّف` and `عرف` are the same word.

## How it works

1. `lexer.py` removes comments and diacritics, then splits the source into tokens.
2. `parser.py` turns the tokens into nested lists.
3. `evaluator.py` walks the lists and runs them.

Diacritics are removed in the lexer, so the parser and evaluator only see one spelling of each word.

## Limits

This is an early version. It has no strings, loops or automated tests yet.
