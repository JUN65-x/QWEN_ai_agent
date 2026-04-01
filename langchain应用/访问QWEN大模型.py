from langchain_community.llms.tongyi import Tongyi

model = Tongyi(model="qwen-max")

#调用invoke方法

res = model.invoke(input="请介绍一下你自己")

print(res)