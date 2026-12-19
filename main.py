# AI 英语陪练 App —— V2 总结版
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com",
)

scenes = {
    "1": {"name": "Hotel", "opening": "Welcome! Do you have a reservation?"},
    "2": {"name": "Airport", "opening": "May I see your passport, please?"},
    "3": {"name": "Restaurant", "opening": "Good evening! What would you like to order?"},
}


def save_history(name, scene_name, history):
    with open("practice_log.txt", "a", encoding="utf-8") as f:
        for sentence in history:
            f.write(f"{name} | {scene_name} | {sentence}\n")


def make_summary(messages):
    # 提示词：让 AI 回顾对话，给总结
    ask = messages + [
        {"role": "user", "content": "练习结束。请用中文总结：1) 我这次说得好的地方 2) 最常见的3个错误及正确说法 3) 下次练习的一个建议。简短一点。"}
    ]
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=ask,
    )
    return response.choices[0].message.content


name = input("What's your name? ")
print(f"Hello, {name}! Choose a scene:")
print("1. Hotel  2. Airport  3. Restaurant")

choice = input("Your choice (1/2/3): ")
scene = scenes.get(choice, scenes["1"])

print(f"--- Scene: {scene['name']} ---")
print("Coach: " + scene["opening"])

messages = [
    {"role": "system", "content": f"You are a friendly English coach in a {scene['name']} scene. Reply in simple English, correct the user's mistakes briefly in Chinese, then continue the conversation with one question. Keep it short."},
    {"role": "assistant", "content": scene["opening"]},
]
history = []

while True:
    user_text = input(f"{name}: ")

    if user_text == "quit":
        save_history(name, scene["name"], history)
        print("Coach: 正在总结这次练习...")
        print(make_summary(messages))
        print(f"Goodbye, {name}! Saved {len(history)} sentences.")
        break

    history.append(user_text)
    messages.append({"role": "user", "content": user_text})

    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=messages,
    )
    reply = response.choices[0].message.content

    messages.append({"role": "assistant", "content": reply})
    print("Coach: " + reply)