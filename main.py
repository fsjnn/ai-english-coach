# AI 英语陪练 App —— 骨架版 6：简单纠错

scenes = {
    "1": {"name": "Hotel", "opening": "Welcome! Do you have a reservation?"},
    "2": {"name": "Airport", "opening": "May I see your passport, please?"},
    "3": {"name": "Restaurant", "opening": "Good evening! What would you like to order?"},
}


def coach_reply(text):
    t = text.lower()
    if "hello" in t or "hi" in t:
        return "Hello! How are you today?"
    if "how are you" in t:
        return "I am fine, thank you. And you?"
    if "thank" in t:
        return "You are welcome!"
    if "my name is" in t or "reservation" in t:
        return "Thank you. One moment, please."
    return "Good try! Tell me more."


def check_sentence(text):
    # 返回纠错提示列表，没问题就返回空列表
    tips = []
    s = text.strip()
    if " i " in f" {s} " or s.startswith("i "):
        tips.append("Tip: 'I' should be capital.")
    if s and not s[0].isupper():
        tips.append("Tip: Start with a capital letter.")
    if s and s[-1] not in ".!?":
        tips.append("Tip: End with . or ? or !")
    return tips


def save_history(name, scene_name, history):
    with open("practice_log.txt", "a", encoding="utf-8") as f:
        for sentence in history:
            f.write(f"{name} | {scene_name} | {sentence}\n")


name = input("What's your name? ")
print(f"Hello, {name}! Choose a scene:")
print("1. Hotel  2. Airport  3. Restaurant")

choice = input("Your choice (1/2/3): ")
scene = scenes.get(choice, scenes["1"])

print(f"--- Scene: {scene['name']} ---")
print("Coach: " + scene["opening"])

history = []

while True:
    user_text = input(f"{name}: ")

    if user_text == "quit":
        save_history(name, scene["name"], history)
        print(f"Coach: Goodbye, {name}! Saved {len(history)} sentences.")
        break

    history.append(user_text)
    print("Coach: " + coach_reply(user_text))
    for tip in check_sentence(user_text):
        print("  " + tip)