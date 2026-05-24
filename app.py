import streamlit as st
from agent import app
import uuid

# הגדרות כותרת לעמוד
st.set_page_config(page_title="Mini NotebookLM", page_icon="📚")
st.title("📚 Mini NotebookLM Clone")
st.subheader("אספי מקורות מידע וסכמי אותם בעזרת ה-Agent שלך")

# עיצוב CSS כדי שהטקסט באנגלית יוצג משמאל לימין בצורה יפה
st.markdown("""
    <style>
    .ltr-text {
        direction: ltr;
        text-align: left;
        background-color: #f1f3f6;
        padding: 15px;
        border-radius: 10px;
        color: #1c1c1c;
    }
    </style>
""", unsafe_allow_html=True)

# פונקציית עזר לניקוי הטקסט מהג'יבריש הטכני
def extract_clean_text(agent_response):
    # אם התגובה הגיעה כרשימה (כמו בצילום מסך שלך)
    if isinstance(agent_response, list) and len(agent_response) > 0:
        item = agent_response[0]
        if isinstance(item, dict) and 'text' in item:
            return item['text']
    # אם זו מחרוזת טקסט רגילה
    return str(agent_response)

# אתחול מזהה שיחה ייחודי בזיכרון של הדפדפן
if "thread_id" not in st.session_state:
    st.session_state.thread_id = str(uuid.uuid4())
if "messages" not in st.session_state:
    st.session_state.messages = []

config = {"configurable": {"thread_id": st.session_state.thread_id}}

# הצגת היסטוריית ההודעות בצ'אט
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        if msg["role"] == "assistant":
            st.markdown(f'<div class="ltr-text">{msg["content"]}</div>', unsafe_allow_html=True)
        else:
            st.write(msg["content"])

# תיבת קלט לכתיבת הודעה חדשה
user_input = st.chat_input("על איזה נושא תרצי לאסוף מידע היום?")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)

    # הפעלת ה-Agent
    with st.chat_message("assistant"):
        with st.spinner("ה-Agent חושב ומחפש מקורות..."):
            events = app.stream({"messages": [("user", user_input)]}, config, stream_mode="values")
            
            raw_msg = ""
            for event in events:
                if "messages" in event:
                    raw_msg = event["messages"][-1].content
            
            # כאן אנחנו מנקים את ההודעה מכל הקידוד המסורבל
            clean_msg = extract_clean_text(raw_msg)
            
            st.markdown(f'<div class="ltr-text">{clean_msg}</div>', unsafe_allow_html=True)
            st.session_state.messages.append({"role": "assistant", "content": clean_msg})

# בדיקה: האם ה-Agent הגיע לנקודת העצירה (Breakpoint) ומחכה לאישור שלנו?
snapshot = app.get_state(config)

if snapshot.next:
    st.warning("⚠️ ה-Agent מצא מקורות פוטנציאליים וממתין לאישור שלך כדי להמשיך לסיכום המידע!")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("✅ אשר את המקורות והמשך לסיכום"):
            with st.chat_message("assistant"):
                with st.spinner("מעבד את המקורות ומכין סיכום..."):
                    events = app.stream(None, config, stream_mode="values")
                    
                    raw_msg = ""
                    for event in events:
                        if "messages" in event:
                            raw_msg = event["messages"][-1].content
                    
                    clean_msg = extract_clean_text(raw_msg)
                    st.markdown(f'<div class="ltr-text">{clean_msg}</div>', unsafe_allow_html=True)
                    st.session_state.messages.append({"role": "assistant", "content": clean_msg})
            st.rerun()
            
    with col2:
        if st.button("❌ עצור / דחה את המקורות"):
            st.error("הפעולה בוטלה על ידי המשתמש.")