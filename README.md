# Heisenberg — هايزنبرغ

<div dir="rtl">

## ما هي هايزنبرغ؟

هايزنبرغ لغة برمجة صغيرة تُكتب بالعربية: كلماتها عربية، وأرقامها يمكن أن تكون عربية (٠–٩)، وملفاتها تنتهي بالامتداد `.ھ`. الهدف منها أن يكتب المبتدئ العربي برنامجه الأول بلغته، دون أن تقف الإنجليزية في طريقه.

## مثال

```
؛ برنامج أول بلغة هايزنبرغ
(عرّف مربع (دالة (ن) (ضرب ن ن)))
(اطبع (مربع ٥))

(عرّف مضروب (دالة (ن)
  (إذا (أصغر ن ٢) ١ (ضرب ن (مضروب (طرح ن ١))))))
(اطبع (مضروب ٥))
```

النتيجة:

```
25
120
```

## كلمات اللغة

| الكلمة | معناها |
| --- | --- |
| `عرّف` | إعطاء اسم لقيمة أو دالة |
| `دالة` | إنشاء دالة |
| `إذا` | اختيار بين أمرين حسب شرط |
| `اطبع` | إظهار النتيجة على الشاشة |
| `جمع` `طرح` `ضرب` `قسمة` | العمليات الحسابية |
| `أصغر` `أكبر` `يساوي` | المقارنة |

- كل أمر يُكتب بين قوسين، والكلمة الأولى هي اسم العملية: `(جمع ١ ٢)`.
- التعليق يبدأ بالفاصلة المنقوطة `؛` أو `;` ويستمر إلى نهاية السطر.
- التشكيل لا يغيّر المعنى: `عرّف` و `عرف` كلمة واحدة.

## التشغيل

تحتاج إلى [بايثون ٣](https://www.python.org/downloads/) فقط، ثم من مجلد المشروع:

```
python heisenberg/main.py heisenberg/مثال.ھ
```

## المساهمة

المشروع في بدايته، وكل مساهمة مرحّب بها: اقتراح كلمة جديدة، كتابة مثال، تحسين الشرح، أو الإبلاغ عن خطأ.

</div>

---

## In English

Heisenberg is a small programming language written in Arabic: Arabic keywords, optional Arabic numerals, and source files ending in `.ھ`. It aims to let Arabic-speaking beginners write their first program in their own language.

It needs only [Python 3](https://www.python.org/downloads/). From the project folder, run the example with:

```
python heisenberg/main.py heisenberg/مثال.ھ
```

The project is at an early stage and contributions of any kind are welcome: new words, examples, clearer explanations, or bug reports.
