import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.tools.tavily_search import TavilySearchResults
from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.memory import MemorySaver

# 1. טעינת מפתחות ה-API מקובץ ה-.env
load_dotenv()

# 2. הגדרת כלי החיפוש של Tavily
search_tool = TavilySearchResults(max_results=5)
tools = [search_tool]

# 3. הגדרת מודל ה-LLM דרך Google Gemini (פתוח בנטפרי)
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash", 
    temperature=0.5
)

# 4. הנחיות ל-Agent (System Prompt)
system_prompt = (
    "You are a research assistant inspired by NotebookLM. "
    "Your job is to collect information on the user's requested topic using the web search tool. "
    "After finding the relevant sources, list the titles, URLs, and a short snippet of each source. "
    "Then, wait for the user to approve or reject these sources. "
    "Once the user approves, provide a comprehensive initial summary of the approved content."
)

# 5. ניהול זיכרון
memory = MemorySaver()

# 6. יצירת ה-Agent המלא עם נקודת עצירה לפני הפעלת הכלים
app = create_react_agent(
    model=llm,
    tools=tools,
    prompt=system_prompt,
    checkpointer=memory,
    interrupt_before=["tools"]
)