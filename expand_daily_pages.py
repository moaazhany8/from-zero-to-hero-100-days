from pathlib import Path
import re

ROOT = Path(__file__).parent
ROADMAP = ROOT / "ROADMAP.md"

PHASES = {
    (1, 10): {
        "name": "Foundations",
        "primary": "[Elzero Mastering Python](https://www.youtube.com/playlist?list=PLDoPjvoNmBAyE_gei5d18qkfIe-Z8mocs)",
        "backup": "[CS50P](https://cs50.harvard.edu/python/) — استخدم Week 0/1 أو الأسبوع المطابق للموضوع.",
        "slides": "[Python official tutorial](https://docs.python.org/3/tutorial/) و[Pro Git](https://git-scm.com/book/en/v2)",
        "practice": "[GitHub Skills: Introduction to GitHub](https://github.com/skills/introduction-to-github) و[Requests quickstart](https://requests.readthedocs.io/en/latest/user/quickstart/)",
        "exact": "شاهد الفيديو/الجزء المطابق لعنوان اليوم فقط. البديل الإنجليزي هو CS50P؛ لا تشاهد الكورسين كاملين.",
    },
    (11, 22): {
        "name": "Math and Data",
        "primary": "[3Blue1Brown — Essence of Linear Algebra](https://www.youtube.com/playlist?list=PLZHQObOWTQDMsr9K-rj53DwVRMYO3t5Yr) أو [Kaggle Learn](https://www.kaggle.com/learn)",
        "backup": "[Khan Academy Statistics and Probability](https://www.khanacademy.org/math/statistics-probability) و[StatQuest](https://www.youtube.com/@statquest)",
        "slides": "[MIT 18.06 Linear Algebra](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/) و[NumPy quickstart](https://numpy.org/doc/stable/user/quickstart.html)",
        "practice": "[Kaggle Pandas](https://www.kaggle.com/learn/pandas) و[Data Cleaning](https://www.kaggle.com/learn/data-cleaning)",
        "exact": "شاهد فيديو أو فيديوهين عن مفهوم اليوم، ثم طبّقه في Notebook. لو الشرح البصري غير مناسب، انتقل مباشرة إلى Khan Academy/StatQuest.",
    },
    (23, 42): {
        "name": "Machine Learning",
        "primary": "[Google Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course)",
        "backup": "[StatQuest Machine Learning](https://www.youtube.com/@statquest) أو شرح [CampusX](https://www.youtube.com/@campusx-official) للموضوع نفسه.",
        "slides": "[scikit-learn User Guide](https://scikit-learn.org/stable/user_guide.html)",
        "practice": "[Kaggle Intro to Machine Learning](https://www.kaggle.com/learn/intro-to-machine-learning) و[Intermediate ML](https://www.kaggle.com/learn/intermediate-machine-learning)",
        "exact": "من Google MLCC افتح الوحدة التي تحمل اسم موضوع اليوم فقط. اقرأ قسم scikit-learn المطابق، ثم نفّذ تجربة صغيرة قبل مشروع اليوم.",
    },
    (43, 60): {
        "name": "Deep Learning and Vision",
        "primary": "[PyTorch Beginner Tutorials](https://pytorch.org/tutorials/beginner/basics/intro.html)",
        "backup": "[Karpathy — Neural Networks: Zero to Hero](https://github.com/karpathy/nn-zero-to-hero) أو [fast.ai](https://course.fast.ai/)",
        "slides": "[Stanford CS231n notes](https://cs231n.github.io/)",
        "practice": "[PyTorch Transfer Learning tutorial](https://pytorch.org/tutorials/beginner/transfer_learning_tutorial.html)",
        "exact": "اقرأ صفحة PyTorch المطابقة لعنوان اليوم وشغّل الـminimal example. لو احتجت intuition، شاهد محاضرة Karpathy المقابلة فقط.",
    },
    (61, 75): {
        "name": "NLP, Transformers and LLMs",
        "primary": "[Hugging Face NLP Course](https://huggingface.co/learn/nlp-course/chapter1/1)",
        "backup": "[The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/) و[Karpathy Zero to Hero](https://github.com/karpathy/nn-zero-to-hero)",
        "slides": "[Hugging Face Transformers docs](https://huggingface.co/docs/transformers/index) و[CS224n](https://web.stanford.edu/class/cs224n/)",
        "practice": "[Hugging Face Tasks](https://huggingface.co/tasks) و[OpenAI Cookbook](https://cookbook.openai.com/)",
        "exact": "افتح chapter/section في Hugging Face الذي يطابق موضوع اليوم. استخدم Illustrated Transformer للرسومات، ثم نفّذ المثال على بياناتك.",
    },
    (76, 100): {
        "name": "RAG, Agents and Production",
        "primary": "[LlamaIndex RAG guide](https://docs.llamaindex.ai/en/stable/understanding/rag/) أو [Full Stack Deep Learning](https://fullstackdeeplearning.com/)",
        "backup": "[Pinecone RAG guide](https://www.pinecone.io/learn/retrieval-augmented-generation/) و[LangGraph docs](https://langchain-ai.github.io/langgraph/)",
        "slides": "[Made With ML](https://madewithml.com/) و[OWASP LLM Top 10](https://owasp.org/www-project-top-10-for-large-language-model-applications/)",
        "practice": "[FastAPI tutorial](https://fastapi.tiangolo.com/tutorial/) و[Docker Get Started](https://docs.docker.com/get-started/)",
        "exact": "اقرأ الصفحة المطابقة لموضوع اليوم، وابنِ الجزء المطلوب داخل مشروع RAG/Capstone. لو الإطار الأول مربك، نفّذ نفس الفكرة بـPython وFAISS أولًا.",
    },
}


def phase_for(day):
    for (start, end), data in PHASES.items():
        if start <= day <= end:
            return data
    raise ValueError(day)


def parse_roadmap():
    text = ROADMAP.read_text(encoding="utf-8")
    days = {}
    current = None
    for line in text.splitlines():
        m = re.match(r"### Day (\d{3}) — (.+)", line)
        if m:
            current = int(m.group(1))
            days[current] = {"topic": m.group(2), "learn": "", "build": ""}
            continue
        if current is None:
            continue
        if line.startswith("- **Learn:**"):
            days[current]["learn"] = line.split("**Learn:**", 1)[1].strip()
        elif line.startswith("- **Build:**"):
            days[current]["build"] = line.split("**Build:**", 1)[1].strip()
    if len(days) != 100:
        raise RuntimeError(f"Expected 100 roadmap days, found {len(days)}")
    return days


def render(day, item):
    p = phase_for(day)
    return f'''# Day {day:03d} — {item["topic"]}

**الهدف العملي:** {item["learn"]}

## مسار المذاكرة المحدد

- **المصدر الأساسي:** {p["primary"]}
- **البديل الجاهز:** {p["backup"]}
- **Slides / documentation:** {p["slides"]}
- **التطبيق:** {p["practice"]}

**تذاكر إيه بالضبط؟** {p["exact"]} الموضوع المحدد لهذا اليوم هو: **{item["topic"]}**. لا تنتقل لفيديو عشوائي ولا تشاهد Playlist كاملة؛ افتح الجزء المطابق للاسم ثم ارجع للتطبيق.

ولقائمة كل مواد المرحلة، راجع [Phase Materials](../../resources/PHASE_MATERIALS.md). لو المصدر الأساسي لم يناسبك، استخدم البديل في نفس اليوم ولا تجمع المصدرين كاملين.

## Build — مخرج اليوم

{item["build"]}

نفّذ الحل من الصفر، واحفظه داخل مجلد اليوم. أضف README قصيرًا يشرح المدخلات، المخرجات، قرارًا تقنيًا واحدًا، ومشكلة واجهتك وكيف حللتها.

## Definition of Done

- [ ] أنهيت الجزء المحدد من المصدر الأساسي أو البديل.
- [ ] كتبت ملاحظات من 5–10 سطور بصياغتك.
- [ ] المخرج يعمل من أمر واضح ويمكن لشخص آخر تشغيله.
- [ ] أضفت اختبارًا أو حالة فشل مناسبة لموضوع اليوم.
- [ ] حفظت Screenshot أو نتيجة تشغيل عند الحاجة.
- [ ] عملت commit برسالة `day {day:03d}: {item["topic"].lower()}`.
- [ ] حدّثت صف اليوم في Notion بالرابط والدليل.

## تقسيم 3 ساعات

- **45 دقيقة:** المصدر الأساسي أو البديل، مع تدوين الملاحظات.
- **90 دقيقة:** تنفيذ الـBuild من الصفر.
- **30 دقيقة:** اختبار حالة صحيحة وحالة فشل، ثم إصلاح واحد.
- **15 دقيقة:** README، commit، وتحديث Notion.

## Evidence

- Commit: `[paste GitHub commit URL]`
- Notes / output: `[paste path or URL]`
- Blocker/question: `[write one sentence]`
'''


def main():
    days = parse_roadmap()
    for day, item in days.items():
        if day == 1:
            continue  # Day 1 has its richer diagnostic exercise written by hand.
        path = ROOT / "days" / f"day-{day:03d}" / "README.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(render(day, item), encoding="utf-8")
    print("expanded", len(days) - 1, "daily pages; preserved Day 1")


if __name__ == "__main__":
    main()
