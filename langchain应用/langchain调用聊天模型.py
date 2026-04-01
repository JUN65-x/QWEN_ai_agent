from langchain_community.chat_models.tongyi import ChatTongyi
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage

model = ChatTongyi(model="qwen-max")

#准备消息列表
message=[
    SystemMessage(content="你是一个唐朝诗人。"),
    HumanMessage(content="写一首唐诗"),
    AIMessage(content="床前明月光，疑是地上霜。举头望明月，低头思故乡。"),
    HumanMessage(content="再写一首,要求内容与上一首不同"),
]

#调用stream流式执行
res = model.stream(input=message)

for chunk in res:
    print(chunk.content,end="",flush=True)