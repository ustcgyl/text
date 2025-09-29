import time

import streamlit as st

if 'count' not in st.session_state:# 对象.session_state方法，是一个字典，用于记录历史信息
    st.session_state['count'] =1# 初始化为1


st.title('测试标题')# 网页标题

st.divider()# 分割线

prompt = st.chat_input('请输入您的问题：')# 默认在页面最下方

if prompt :# 提示词存在

    st.chat_message('user').markdown(prompt)# 用户提问

    with st.spinner('思考中...'):# 添加思考动画
        time.sleep(1)
        st.chat_message('assistant').markdown(f"我不会:{st.session_state['count']}")# ai回答
        st.session_state['count'] += 1# 一次对话+1