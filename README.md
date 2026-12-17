# strands-agent-ar — أول Agent بالعربي

قالب جاهز للتشغيل لبناء مساعد ذكاء اصطناعي بـ
[Strands Agents](https://strandsagents.com) و Gemini، بيرد عليك
**بالمصري**، وبيعرف يقرأ صفحات ويب لايف وسيرفرات محلية عندك في البيت.

> A ready-to-run Strands + Gemini agent starter that answers in
> Egyptian Arabic, with a read-only web-fetch tool and optional
> Tavily web search via hosted MCP. Free Gemini key, no card needed.

## ليه Gemini مش Bedrock؟

- الافتراضي في Strands هو Bedrock وبيحتاج حساب AWS — إعداد أتقل.
- Gemini له مفتاح **مجاني** من Google AI Studio من غير بطاقة،
  وحصة `gemini-3.5-flash-lite` اليومية كبيرة فمش هتخلص في جلسة تجربة.

## التشغيل (بايثون 3.10+)

هات مفتاح مجاني من https://aistudio.google.com (Get API key)، وبعدين:

ويندوز (PowerShell):

```powershell
git clone https://github.com/iTamawy/strands-agent-ar.git
cd strands-agent-ar
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
$env:GEMINI_API_KEY = "مفتاحك-هنا"
python agent.py
```

ماك / لينكس:

```bash
git clone https://github.com/iTamawy/strands-agent-ar.git
cd strands-agent-ar
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export GEMINI_API_KEY="مفتاحك-هنا"
python agent.py
```

المفتاح بتاعك انت — **متبعتهوش في شات أبداً**، ولا تحطه جوه الكود،
ولا ترفعه على GitHub. بيتحط في متغير بيئة بس.

## إيه اللي هيحصل؟

الـ Agent بيرد على أي سؤال بالمصري، ولو مش عارف بيقول إنه مش عارف
بدل ما يخمن. جرّب تسأله: «شوفلي محتوى صفحة example.com» — هيستخدم
أداة `fetch_url` لوحده.

## الأدوات اللي جاية معاه

- **`fetch_url`** (`web_tools.py`): قراءة بس. بتجيب نص أي صفحة ويب
  أو سيرفر محلي عندك في البيت (زي `http://192.168.1.10:8080/status`).
  مبتسجلش دخول ومبتغيرش حاجة.
- **بحث Tavily** (`tavily_mcp.py`، اختياري): بحث ويب حقيقي عبر
  سيرفر MCP مستضاف من Tavily — من غير تثبيت أي حاجة عندك. هات
  مفتاح مجاني من https://app.tavily.com وحطه في `TAVILY_API_KEY`،
  ووصّله زي ما هو مشروح في أول الملف. من غير مفتاح، الـ Agent
  بيشتغل عادي بـ `fetch_url` بس.

## واجهة ويب (بدل التيرمينال)

```powershell
pip install streamlit
streamlit run app.py
```

هيفتح http://localhost:8501 — واجهة شات في المتصفح لنفس الـ Agent.
المفتاح لازم يكون متظبط قبلها بنفس الطريقة.

## تضيف أداة من عندك

أي دالة بايثون عليها `@tool` تبقى أداة يقدر الـ Agent يستخدمها:

```python
from strands import tool

@tool
def add(a: int, b: int) -> int:
    """اجمع رقمين."""
    return a + b
```

وبعدين ضيفها في قائمة `tools` في `agent.py`.

## ملحوظات أمان

- مفيش تداول هنا ومفيش فلوس ومفيش كتابة ملفات.
- الأدوات قراءة بس افتراضياً. لو ضفت أداة بتغير حاجة، خليك واعي
  إن الـ Agent ممكن يستدعيها لوحده.

## المصادر الرسمية

- Strands quickstart: https://strandsagents.com/docs/user-guide/sdk/quickstart/python/
- Gemini provider: https://strandsagents.com/docs/user-guide/sdk/model-providers/google/

## License

MIT
