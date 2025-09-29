import time
from itertools import count

import streamlit as st


if 'count' not in st.session_state:# 对象.session_state方法，是一个字典，用于记录历史信息
    st.session_state['count'] =1# 初始化为1
if 'messages' not in st.session_state:
    st.session_state['messages'] = []# 初始化消息字典为一个空列表

st.title('测试标题')# 网页标题

st.divider()# 分割线

prompt = st.chat_input('请输入您的问题：')# 消息输入框，默认在页面最下方

if prompt:# 用户输入时
    st.session_state['messages'].append({"role":"user","content":prompt})# 将用户信息与输入内容存放在消息字典中

    for mes in st.session_state['messages']:# 展示所有历史记录
        st.chat_message(mes['role']).markdown(mes['content'])# 按两种不同角色进行内容渲染输出

    with st.spinner('思考中...'):# 模拟一秒的思考行为
        time.sleep(1)
        response=f'我不会{st.session_state["count"]}'# ai的回答
        st.session_state['messages'].append({'role':'assistant','content':response})# 将ai信息与ai回答存放在消息字典中
        st.session_state['count']+=1
        st.chat_message('assistant').markdown(response)# 对象.chat（）方法 和模型进行对话，调用会使用cuda加速
