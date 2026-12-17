"""واجهة ويب (Streamlit) لنفس الـ Agent.

Web chat page for the same agent. Save as app.py (NOT streamlit.py —
that name shadows the streamlit package), then run in the same venv
with the key set:

    pip install streamlit
    streamlit run app.py

Open http://localhost:8501. The agent is created lazily on the first
message, so the page loads even before the key is set.
"""

import streamlit as st

from agent import build_agent

st.set_page_config(page_title="Strands Agent", page_icon="🤖")
st.title("🤖 مساعدي")
st.caption("Strands agent + Gemini — اسأل عن أي حاجة")

if "messages" not in st.session_state:
    st.session_state.messages = []
if "agent" not in st.session_state:
    st.session_state.agent = None

for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

if prompt := st.chat_input("اسأل عن أي حاجة..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    with st.chat_message("assistant"):
        with st.spinner("بفكر..."):
            try:
                if st.session_state.agent is None:
                    st.session_state.agent = build_agent()
                answer = str(st.session_state.agent(prompt))
            except Exception as e:
                answer = f"حصل خطأ: {e}"
        st.markdown(answer)
    st.session_state.messages.append({"role": "assistant", "content": answer})
