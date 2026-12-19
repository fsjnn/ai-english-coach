# AI 英语陪练 App —— 完整版（带密码）
import os
import asyncio
import streamlit as st
import edge_tts
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

api_key = os.getenv("DEEPSEEK_API_KEY") or st.secrets.get("DEEPSEEK_API_KEY")
client = OpenAI(api_key=api_key, base_url="https://api.deepseek.com")

app_password = os.getenv("APP_PASSWORD") or st.secrets.get("APP_PASSWORD")

if "unlocked" not in st.session_state:
    st.session_state.unlocked = False

if not st.session_state.unlocked:
    st.title("AI English Coach")
    pwd = st.text_input("Password", type="password")
    if st.button("Enter"):
        if pwd == app_password:
            st.session_state.unlocked = True
            st.rerun()
        else:
            st.error("密码不对")
    st.stop()

SCENES = {
    "Hotel": "Welcome! Do you have a reservation?",
    "Airport": "May I see your passport, please?",
    "Restaurant": "Good evening! What would you like to order?",
    "Shopping": "Hi! Are you looking for anything special today?",
    "Taxi": "Hello! Where would you like to go?",
    "Daily Chat": "Hi! How was your day?",
    "Asking Directions": "Hi! You look a little lost. Can I help you?",
    "Subway & Bus": "Hello! Which station are you going to?",
    "Making Friends": "Hi! I'm Alex. What's your name?",
}


async def make_voice(text):
    tts = edge_tts.Communicate(text, voice="en-US-AriaNeural")
    await tts.save("coach.mp3")


def speak(text):
    asyncio.run(make_voice(text))
    with open("coach.mp3", "rb") as f:
        st.audio(f.read(), format="audio/mp3")


def new_game(scene_name, level):
    st.session_state.messages = [
        {"role": "system", "content": f"You are a friendly English coach in a {scene_name} scene. The student's level is {level}. Reply in simple English, correct mistakes briefly in Chinese, then ask one question. Keep it short."},
        {"role": "assistant", "content": SCENES[scene_name]},
    ]
    st.session_state.scene = scene_name


st.title("AI English Coach")

with st.sidebar:
    scene_name = st.selectbox("Choose a scene", list(SCENES.keys()))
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