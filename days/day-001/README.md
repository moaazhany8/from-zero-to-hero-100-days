# Day 001 — Python foundations: variables, types and execution

أنت قلت إنك عارف أساسيات Python، لذلك اليوم ده **مراجعة تشخيصية** وليس مشاهدة عمياء. لو تقدر تنجز التمرين من غير نسخ، خلّص اليوم بدري وانتقل لليوم الثاني.

## ماذا تتعلم اليوم؟

- تشغيل Python من الطرفية أو Colab.
- المتغيرات وقواعد التسمية.
- `int`, `float`, `str`, `bool`.
- العمليات الحسابية والمقارنة.
- `print`, `input`, والتحويل بين الأنواع.
- قراءة رسالة الخطأ البسيطة.

## المادة الأساسية — عربي

شاهد **أول 6 فيديوهات فقط** من قائمة Elzero، لا تفتح القائمة كلها:

- [Mastering Python — Elzero Web School](https://www.youtube.com/playlist?list=PLDoPjvoNmBAyE_gei5d18qkfIe-Z8mocs)
- [ملخص المتغيرات المكتوب](https://elzero.org/python-variables-part-one/)

الهدف هو فهم المقدمة، تشغيل Python، المتغيرات والأنواع والعمليات الأساسية. لا تحتاج إنهاء Playlist كاملة اليوم.

## البديل الإنجليزي المجاني

استخدمه بدل العربي، وليس بالإضافة إليه:

- [CS50P — Introduction to Programming with Python](https://cs50.harvard.edu/python/)
- من CS50P تابع **Week 0 فقط** ثم Problem Set 0.
- [Python official tutorial — Introduction](https://docs.python.org/3/tutorial/introduction.html)

## التطبيق العملي — 90 دقيقة

أنشئ ملفًا اسمه `day_001_foundations.py` واكتب برنامجًا اسمه **AI Learner Profile**:

1. يطلب الاسم، السن، عدد ساعات المذاكرة، والهدف.
2. يحوّل السن وساعات المذاكرة إلى أرقام آمنة.
3. يحسب عدد ساعات المذاكرة في 100 يوم.
4. يطبع تقريرًا منسقًا.
5. يرفض قيمة غير رقمية برسالة مفهومة بدل أن ينهار.

```python
name = input("Your name: ").strip()
age_text = input("Your age: ").strip()
hours_text = input("Study hours per day: ").strip()
goal = input("Your AI goal: ").strip()

try:
    age = int(age_text)
    hours_per_day = float(hours_text)
except ValueError:
    print("Age must be an integer and study hours must be a number.")
    raise SystemExit(1)

if age <= 0 or hours_per_day <= 0:
    print("Age and study hours must be positive.")
    raise SystemExit(1)

print("\\n--- AI Learner Profile ---")
print(f"Name: {name}")
print(f"Goal: {goal}")
print(f"100-day study hours: {hours_per_day * 100:.1f}")
```

## اختبار سريع

اكتب إجاباتك في `notes.md` من غير بحث:

1. الفرق بين `str` و`int` إيه؟
2. ليه `input()` يحتاج تحويلًا قبل الحساب؟
3. الفرق بين `=` و`==`؟
4. ماذا يحدث لو أدخل المستخدم `three` بدل رقم؟
5. لماذا استخدمنا `.strip()`؟

## Definition of done

- [ ] شاهدت مصدرًا واحدًا فقط: العربي أو CS50P.
- [ ] البرنامج يعمل بقيم صحيحة.
- [ ] البرنامج يرفض قيمًا غير صحيحة.
- [ ] كتبت إجابات الأسئلة الخمسة.
- [ ] رفعت `day_001_foundations.py` و`notes.md`.
- [ ] عملت commit برسالة: `day 001: python foundations`.

## 3-hour routine

- 45 دقيقة مشاهدة/قراءة.
- 90 دقيقة كتابة وتجربة.
- 30 دقيقة أسئلة وتصحيح.
- 15 دقيقة commit وتحديث Notion.

## Evidence

- Commit: `[paste GitHub commit URL]`
- Notes: `[paste notes URL or local path]`
- Blocker/question: `[write one sentence]`
