# AI 英语陪练 App —— 骨架版
# 功能：打招呼 -> 你说一句，它回一句 -> 输入 quit 退出

print("Hello! I am your English coach.")
print("Type an English sentence, or type 'quit' to exit.")

# while True 表示一直循环，直到里面喊停
while True:
    # input() 等你打字，按回车后把你打的内容存进 user_text
    user_text = input("You: ")

    # if 判断：如果你打的是 quit，就告别并退出循环
    if user_text == "quit":
        print("Coach: Goodbye! See you next time.")
        break  # break 跳出 while 循环，程序结束

    # 其他情况：把你说的话原样回给你（以后这里换成 AI 回复）
    print("Coach: You said: " + user_text)
