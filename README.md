# 📚 Mini NotebookLM Clone - AI Agent Research Assistant

פרויקט זה הוא חיקוי ממוקד של שלב איסוף וסיכום המידע בכלי העוצמתי **NotebookLM** של גוגל.  
הפרויקט מציג סוכן בינה מלאכותית (AI Agent) אוטונומי, שמסוגל לקבל נושא מהמשתמש, לחקור אותו באינטרנט באמצעות מנוע החיפוש Tavily, להציג את המקורות לביקורת אנושית (**Human in the Loop**), ולאחר אישור המשתמש – להפיק סיכום מקיף ומדויק.

---

## 🛠️ טכנולוגיות וכלים (Tech Stack)

- **LangChain & LangGraph**: ניהול זרימת העבודה של ה-Agent, הגדרת נקודות עצירה (Breakpoints) וניהול זיכרון באמצעות `MemorySaver`.
- **Google Gemini (gemini-2.5-flash)**: מודל השפה המרכזי שמניע את מחשבות ה-Agent (מותאם לעבודה חלקה ברשת נטפרי).
- **Tavily Search API**: מנוע חיפוש ייעודי עבור סוכני AI לאיסוף מקורות מידע מהאינטרנט.
- **Streamlit**: ממשק משתמש (UI) נקי, ריאקטיבי וידידותי לצ'אט עם ה-Agent.

---

## 🚀 איך להריץ את הפרויקט אצלכם?

### 1. שיבוט הפרויקט (Clone) והתקנת ספריות
פתחו את הטרמינל והריצו את הפקודות הבאות:
```bash
# התקנת הספריות הנדרשות
pip install streamlit langchain-google-genai langchain-community langgraph python-dotenv

🧩 תהליך העבודה באפליקציה (Human in the Loop)
הזנת נושא: המשתמש מבקש מידע על נושא מסוים.

עצירה לאישור: ה-Agent מוצא 5 מקורות רלוונטיים ברשת, מציג את הכותרות, הקישורים והתקצירים שלהם, ונעצר (interrupt_before=["tools"]).

החלטת משתמש: האפליקציה מציגה שני כפתורים:

✅ אשר את המקורות והמשך לסיכום - ה-Agent ימשיך לעבד את המידע ויציג סיכום מקיף.

❌ עצור / דחה את המקורות - הפעולה תבוטל.

💡 דוגמאות לשאלות שה-Agent יודע לחקור ולענות עליהן
ה-Agent מותאם לחקירת נושאים אקטואליים וטכנולוגיים (מומלץ לשאול באנגלית לקבלת תוצאות עשירות יותר):

Tell me about the latest developments in quantum computing (מחשוב קוונטי)

What are the recent breakthroughs in nuclear fusion energy as of 2025/2026? (היתוך גרעיני)

Summarize the current state of autonomous driving regulations in Europe (רכבים אוטונומיים)

What are the newest features introduced in the latest Gemini 2.5 models? (חידושי בינה מלאכותית)