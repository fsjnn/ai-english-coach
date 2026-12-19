# AI 英语陪练 App —— 骨架版 4：选场景

# dict：键是编号，值是场景信息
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


name = input("What's your name? ")
print(f"Hello, {name}! Choose a scene:")
print("1. Hotel  2. Airport  3. Restaurant")

choice = input("Your choice (1/2/3): ")
# 按编号查场景，查不到就默认酒店
scene = scenes.get(choice, scenes["1"])

print(f"--- Scene: {scene['name']} ---")
print("Coach: " + scene["opening"])

history = []

while True:
    user_text = input(f"{name}: ")

    if user_text == "quit":
        print(f"Coach: Goodbye, {name}! Scene: {scene['name']}, sentences: {len(history)}")
        break

    history.append(user_text)
    print("Coach: " + coach_reply(user_text))