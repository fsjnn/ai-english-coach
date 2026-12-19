# AI 英语陪练 App —— 网页语音版
import os
import asyncio
import streamlit as st
import edge_tts
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com",
)


async def make_voice(text):
    # 文字转语音，生成 coach.mp3
    tts = edge_tts.Communicate(text, voice="en-US-AriaNeural")
    await tts.save("coach.mp3")


def speak(text):
    asyncio.run(make_voice(text))
    with open("coach.mp3", "rb") as f:
        st.audio(f.read(), format="audio/mp3")


st.title("AI English Coach")
scene_name = st.selectbox("Choose a scene", ["Hotel", "Airport", "Restaurant"])

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": f"You are a friendly English coach in a {scene_name} scene. Reply in simple English, correct mistakes briefly in Chinese, then ask one question. Keep it short."}
    ]

for msg in st.session_state.messages:
    if msg["role"] != "system":
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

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
        speak(reply)