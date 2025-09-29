import ollama
client=ollama.Client(host="http://localhost:11434")
print(client.list())# 对象.list（）方法  列出有哪些可用模型
print(client.show('deepseek-r1:7b'))# 对象.show（）方法  展示模型详细信息
print(client.ps())# 对象.ps(）方法  输出当前正在运行的模型  （ollama run 模型名）终端执行该命令可以启动模型
while True:
    prompt = input("请输入问题：")
    response = client.chat(# 对象.chat（）方法 和模型进行对话，调用会使用cuda加速
        model='deepseek-r1:7b',
        messages=[{"role": "user", "content": prompt}]
    )
    print(response['message']['content'])
