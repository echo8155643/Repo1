import os
from dotenv import load_dotenv
from openai import OpenAI

# 加载 .env 文件里的密码
load_dotenv()

# 安全地获取 API Key
api_key = os.getenv("DEEPSEEK_API_KEY")

client = OpenAI(
    api_key=api_key,
    base_url="https://api.deepseek.com"
)

print("正在呼叫 AI，请稍候...")
response = client.chat.completions.create(
    model="deepseek-chat",
    messages=[
        {"role": "user", "content": "你好，我是一名大二计算机学生，请用一句话鼓励我！"}
    ]
)

print("\n--- AI 的回复 ---")
print(response.choices[0].message.content)