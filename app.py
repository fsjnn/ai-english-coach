# AI 英语陪练 App —— 完整版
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
    tts = edge_tts.Communicate(text, voice="en-US-AriaNeural")
    await tts.save("coach.mp3")


def speak(text):
    asyncio.run(make_voice(text))
    with open("coach.mp3", "rb") as f:
        st.audio(f.read(), format="audio/mp3")


def new_game(scene_name, level):
    # 开新局：重置对话
    st.session_state.messages = [
        {"role": "system", "content": f"You are a friendly English coach in a {scene_name} scene. The student's level is {level}. Reply in simple English, correct mistakes briefly in Chinese, then ask one question. Keep it short."},
        {"role": "assistant", "content": "Hello! Let's practice. How can I help you today?"},
    ]
    st.session_state.scene = scene_name


st.title("AI English Coach")

# 侧边栏：设置区
with st.sidebar:
    scene_name = st.selectbox("Choose a scene", ["Hotel", "Airport", "Restaurant"])
    level = st.selectbox("Level", ["beginner", "intermediate", "advanced"])
    if st.button("New practice"):
        new_game(scene_name, level)
        st.rerun()
    if st.button("Summary"):
        ask = st.session_state.messages + [
            {"role": "user", "content": "练习结束。请用中文总结：1) 说得好的地方 2) 最常见的3个错误及正确说法 3) 下次建议。简短一点。"}
        ]
        response = client.chat.completions.create(model="deepseek-chat", messages=ask)
        st.write(response.choices[0].message.content)

# 第一次打开或换了场景，自动开新局
if "messages" not in st.session_state or st.session_state.get("scene") != scene_name:
    new_game(scene_name, level)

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