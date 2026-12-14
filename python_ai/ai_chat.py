from client import create_client

def chat_loop():
    client = create_client()
    messages = [
        {"role": "system", "content": "你是一个乐于助人的计算机导师。"}
    ]
    
    print("🚀 AI 助手(流式版)已启动（输入 'exit' 退出）")
    while True:
        user_input = input("\n你: ")
        if user_input.lower() == 'exit':
            print("再见！")
            break
            
        messages.append({"role": "user", "content": user_input})
        
        try:
            # 关键变化：开启 stream=True
            stream = client.chat.completions.create(
                model="deepseek-chat",
                messages=messages,
                stream=True
            )
            
            print("\nAI: ", end="", flush=True) # end="" 不换行，让字连起来
            
            full_reply = ""
            # 像接水一样，一个个 chunk 接收
            for chunk in stream:
                content = chunk.choices[0].delta.content
                if content:
                    print(content, end="", flush=True)
                    full_reply += content
            
            print() # 最后换行
            messages.append({"role": "assistant", "content": full_reply})
            
        except Exception as e:
            print(f"\n❌ 请求出错: {e}")

if __name__ == "__main__":
    chat_loop()