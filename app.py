# AI 英语陪练 App —— 网页版
import os
import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com",
)

st.title("AI English Coach")

scene_name = st.selectbox("Choose a scene", ["Hotel", "Airport", "Restaurant"])

# session_state 是网页的记忆，刷新前一直记着对话
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": f"You are a friendly English coach in a {scene_name} scene. Reply in simple English, correct mistakes briefly in Chinese, then ask one question. Keep it short."}
    ]

# 把历史对话显示出来（system 不显示）
for msg in st.session_state.messages:
    if msg["role"] != "system":
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

# 输入框：你打字回车，user_text 就有值
user_text = st.chat_input("Type in English...")

if user_text:
    st.session_state.messages.append({"role": "user", "content": user_text})
    with st.chat_message("user"):
        st.write(user_text)

    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=st.session_state.messages,
    )
    reply = response.choices[0].message.content

    st.session_state.messages.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.write(reply)