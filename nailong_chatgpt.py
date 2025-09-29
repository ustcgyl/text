import ollama
import streamlit as st


client=ollama.Client(host="http://localhost:11434") # 首先获取ollama客户端client


if 'messages' not in st.session_state:# 初始化历史消息容器
    st.session_state['messages'] = []

st.title('奶龙GPT')# 添加标题

st.divider()# 添加一个分割线

prompt=st.chat_input("请输入问题：")# 创建聊天框让用户输入问题

if prompt:# 用户输入后则开始处理
    st.session_state['messages'].append({"role":"user","content":prompt})# 将用户输入添加到历史消息容器中

    for mes in st.session_state['messages']:# 遍历容器输出所有历史消息
        st.chat_message(mes['role']).markdown(mes['content'])# 根据角色分类输出消息

    with st.spinner("奶龙思考中..."):# AI进行回答
        response=client.chat(model='deepseek-r1:7b',messages=[{"role": "user", "content": prompt}])#调用ollama的chat方法来获取大模型回复
        st.session_state['messages'].append({"role":"assistant","content":response['message']['content']})# 将AI回复也添加到历史消息容器中
        st.chat_message('assistant').markdown(response['message']['content'])# 渲染输出AI的回答