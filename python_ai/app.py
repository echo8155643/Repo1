import streamlit as st
from client import create_client

# 设置网页标题和布局
st.set_page_config(page_title="我的AI导师", page_icon="🤖")
st.title("🤖 AI 导师")
st.caption("基于 DeepSeek 大模型 + Streamlit 构建")

# 初始化客户端和消息历史（保存在 session_state 里，刷新不会丢）
client = create_client()

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": "你是一个乐于助人的计算机导师。"}
    ]

# 把历史消息显示在网页上
for msg in st.session_state.messages:
    if msg["role"] != "system":
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

# 网页底部的输入框
if prompt := st.chat_input("问我任何计算机或AI问题..."):
    # 1. 显示用户的问题
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 2. 调用 AI 并流式显示回答
    with st.chat_message("assistant"):
        stream = client.chat.completions.create(
            model="deepseek-chat",
            messages=st.session_state.messages,
            stream=True
        )
        # 流式把字显示在网页上
        ai_reply = st.write_stream(stream)
    
    # 3. 保存 AI 回复
    st.session_state.messages.append({"role": "assistant", "content": ai_reply})