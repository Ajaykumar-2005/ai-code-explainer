import streamlit as st
import os
import sqlite3
from groq import Groq
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")

conn = sqlite3.connect("history.db", check_same_thread=False)
conn.execute("""CREATE TABLE IF NOT EXISTS history 
    (id INTEGER PRIMARY KEY, code TEXT, language TEXT, analysis TEXT, result TEXT, timestamp TEXT)""")
conn.commit()

st.set_page_config(page_title="AI Code Explainer", page_icon="🤖")

if 'result' not in st.session_state:
    st.session_state.result = None
if 'last_code' not in st.session_state:
    st.session_state.last_code = ""

st.title("AI Code Explainer")

language = st.selectbox("Language", ["Python", "JavaScript", "Java", "C++", "Go", "Rust"], key="lang_sel")
analysis = st.selectbox("Analysis", ["Explain", "Line by Line", "Brief", "Detailed", "Complexity"], key="analysis_sel")
code = st.text_area("Enter your code:", height=200, key="code_input")

col1, col2 = st.columns([2, 1])
with col1:
    analyze_btn = st.button("Analyze", type="primary", key="analyze_btn")
with col2:
    clear_btn = st.button("Clear", key="clear_btn")

if analyze_btn and code:
    prompts = {
        "Explain": "Explain this code simply.",
        "Line by Line": "Explain line by line.",
        "Brief": "One sentence summary.",
        "Detailed": "Detailed explanation.",
        "Complexity": "Time complexity."
    }
    
    with st.spinner("Analyzing... please wait..."):
        try:
            client = Groq(api_key=API_KEY)
            response = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[
                    {"role": "system", "content": prompts[analysis]},
                    {"role": "user", "content": code}
                ],
                max_tokens=2048
            )
            result = response.choices[0].message.content
            
            ts = datetime.now().strftime("%Y-%m-%d %H:%M")
            conn.execute("INSERT INTO history VALUES (NULL,?,?,?,?,?)", 
                (code, language, analysis, result, ts))
            conn.commit()
            
            st.session_state.result = result
            st.session_state.last_code = code
            
        except Exception as e:
            st.error(f"Error: {str(e)}")
            if "rate Limit" in str(e).lower() or "429" in str(e):
                st.warning("Rate limit reached. Wait 1 minute and try again.")

if clear_btn:
    st.session_state.result = None
    st.session_state.last_code = ""
    st.rerun()

st.divider()

if st.session_state.result:
    st.subheader("Result:")
    st.write(st.session_state.result)

st.divider()
st.subheader("History")

c = conn.cursor()
c.execute("SELECT id, code, language, analysis, timestamp FROM history ORDER BY id DESC LIMIT 10")
rows = c.fetchall()

for rid, ccode, lang, an, ts in rows:
    with st.expander(f"#{rid} | {lang} | {an} | {ts}"):
        st.code(ccode[:300] + "..." if len(ccode) > 300 else ccode)

conn.close()
st.caption("Powered by Groq")