import re

# إزالة التشكيل والتطويل: الفتحة والضمة والكسرة والشدة والسكون ... إلخ
DIACRITICS = re.compile(r"[\u064B-\u0652\u0670\u0640]")


def normalize(word):
    return DIACRITICS.sub("", word)


def tokenize(source):
    source = re.sub(r"[;؛][^\n]*", "", source)  # حذف التعليقات
    source = source.replace("(", " ( ").replace(")", " ) ")
    return [normalize(t) for t in source.split()]
