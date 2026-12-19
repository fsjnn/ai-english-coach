# AI 英语陪练 App —— 骨架版 2：记住名字和对话

# 问名字，存进变量 name
name = input("What's your name? ")

# f-string：把 name 拼进招呼语
print(f"Hello, {name}! I am your English coach.")
print("Type an English sentence, or type 'quit' to exit.")

# history 是个空列表，用来存你说过的每句话
history = []

while True:
    user_text = input(f"{name}: ")

    if user_text == "quit":
        # len() 数一数你一共练了几句
        print(f"Coach: Goodbye, {name}! You practiced {len(history)} sentences today.")
        break

    # 把这句话放进筐子
    history.append(user_text)
    print("Coach: You said: " + user_text)