import time

import streamlit as st# 运行指令：streamlit run xxx.py

st.title("吕盈盈")# 对象.title方法：为网页生成一个标题

st.write('你好')# 对象.write方法：在网页中渲染内容

st.divider()# 对象.divider方法:生成一个分隔符

name=st.chat_input('输入您的名字')# 对象.chat_input方法：生成一个输入框
if name:
    st.write(f'你好{name}')

with st.spinner("思考中"):# 对象.spinner方法：等待提示框
    time.sleep(3)
    st.write('思考完成')

st.chat_message('user').markdown('你是谁')# st.chat_message方法：消息容器，支持user,assistant，ai,human四种用户
st.chat_message('assistant').markdown('我是吕盈盈')# 不同角色会有不同背景颜色