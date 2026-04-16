import streamlit as st
import os
import sqlite3
from groq import Groq

try:
    from streamlit.secrets import stSecrets
    API_KEY = stSecrets.get("GROQ_API_KEY", os.getenv("GROQ_API_KEY", ""))
except:
    from dotenv import load_dotenv
    load_dotenv()
    API_KEY = os.getenv("GROQ_API_KEY", "")

conn = sqlite3.connect("history.db", check_same_thread=False)
conn.execute("""CREATE TABLE IF NOT EXISTS history 
    (id INTEGER PRIMARY KEY, code TEXT, language TEXT, analysis TEXT, result TEXT, timestamp TEXT)""")
conn.commit()

st.set_page_config(page_title="AI Code Explainer", page_icon="🤖")

if 'result' not in st.session_state:
    st.session_state.result = None

st.title("AI Code Explainer")

language = st.selectbox("Language", ["Python", "JavaScript", "Java", "C++", "Go", "Rust"])
analysis = st.selectbox("Analysis", ["Explain", "Line by Line", "Brief", "Detailed", "Complexity"])
code = st.text_area("Enter code:", height=200)

col1, col2 = st.columns([2, 1])
with col1:
    analyze = st.button("Analyze", type="primary")
with col2:
    clear = st.button("Clear")

if analyze and code:
    prompts = {"Explain": "Explain.", "Line by Line": "Line by line.", "Brief": "Brief.", "Detailed": "Detailed.", "Complexity": "Complexity."}
    
    with st.spinner("Analyzing..."):
        client = Groq(api_key=API_KEY)
        r = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "system", "content": prompts[analysis]}, {"role": "user", "content": code}]
        )
        from datetime import datetime
        ts = datetime.now().strftime("%Y-%m-%d %H:%M")
        conn.execute("INSERT INTO history VALUES (NULL,?,?,?,?,?)", (code, language, analysis, r.choices[0].message.content, ts))
        conn.commit()
        st.session_state.result = r.choices[0].message.content

if clear:
    st.session_state.result = None
    st.rerun()

st.divider()
if st.session_state.result:
    st.write(st.session_state.result)

st.divider()
st.subheader("History")
c = conn.cursor()
c.execute("SELECT id, code, language, timestamp FROM history ORDER BY id DESC LIMIT 5")
for r in c.fetchall():
    st.caption(f"#{r[0]} {r[2]} {r[3]}")

conn.close()
st.caption("Powered by Groq")