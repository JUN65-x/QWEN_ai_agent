from langchain_community.llms.tongyi import Tongyi

model= Tongyi(model="qwen-max")

res = model.invoke(input="你是谁，你会讲笑话吗？")

for chunk in res:
    print(chunk,end="",flush=True)