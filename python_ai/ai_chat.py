from client import create_client

def chat_loop():
    client = create_client()
    # 消息历史列表，实现多轮记忆的核心
    messages = [
        {"role": "system", "content": "你是一个乐于助人的计算机导师。"}
    ]
    
    print("🚀 AI 助手已启动（输入 'exit' 退出）")
    while True:
        user_input = input("\n你: ")
        if user_input.lower() == 'exit':
            print("再见！")
            break
            
        messages.append({"role": "user", "content": user_input})
        
        try:
            response = client.chat.completions.create(
                model="deepseek-chat",
                messages=messages
            )
            ai_reply = response.choices[0].message.content
            print(f"\nAI: {ai_reply}")
            # 关键：把AI的回答也存进历史，它下次才能记住上下文
            messages.append({"role": "assistant", "content": ai_reply})
        except Exception as e:
            print(f"❌ 请求出错: {e}")

if __name__ == "__main__":
    chat_loop()