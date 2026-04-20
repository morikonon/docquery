import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/ask"

st.title("RAG System for Knowledge Base")

# История сообщений
if "messages" not in st.session_state:
    st.session_state.messages = []

# Отображаем историю
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Новое сообщение
if prompt := st.chat_input("Ask something"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Формируем историю для API
    history_for_api = "\n".join([
        f"{m['role'].capitalize()}: {m['content']}"
        for m in st.session_state.messages
        if m['role'] in ['user', 'assistant']
    ])

    with st.chat_message("assistant"):
        with st.spinner("Answering..."):
            try:
                response = requests.post(API_URL, json={
                    "question": prompt,
                    "history": history_for_api
                })

                if response.status_code == 200:
                    data = response.json()
                    answer = data.get("answer", "No answer.")
                    st.markdown(answer)
                    st.session_state.messages.append({"role": "assistant", "content": answer})
                else:
                    st.error(f"API Error {response.status_code}: {response.text}")

            except Exception as e:
                st.error(str(e))
