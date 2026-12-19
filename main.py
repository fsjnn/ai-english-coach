# AI 英语陪练 App —— 骨架版 3：会接话

def coach_reply(text):
    # 把用户的话转成小写，方便判断
    t = text.lower()
    if "hello" in t or "hi" in t:
        return "Hello! How are you today?"
    if "how are you" in t:
        return "I am fine, thank you. And you?"
    if "thank" in t:
        return "You are welcome!"
    if "my name is" in t:
        return "Nice to meet you!"
    # 都不匹配时，鼓励一句（以后这里换成 AI 回复）
    return "Good try! Tell me more."


name = input("What's your name? ")
print(f"Hello, {name}! I am your English coach.")
print("Type an English sentence, or type 'quit' to exit.")

history = []

while True:
    user_text = input(f"{name}: ")

    if user_text == "quit":
        print(f"Coach: Goodbye, {name}! You practiced {len(history)} sentences today.")
        break

    history.append(user_text)
    # 调用函数，把你的话递进去，拿回复
    reply = coach_reply(user_text)
    print("Coach: " + reply)