from langchain_community.chat_models import ChatTongyi

model = ChatTongyi(model="qwen-max")

message=[
    #(角色，内容) 角色：system：系统消息，human：人类消息，ai：AI消息
    ("system","你是一个唐朝诗人。"),
    ("human","写一首唐诗"),
    ("ai","床前明月光，疑是地上霜。举头望明月，低头思故乡。"),
    ("human","再写一首,要求内容与上一首不同，并且说说自己的创作历程"),
]

#调用stream流式执行
res = model.stream(input= message)

for chunk in res:
    print(chunk.content,end="",flush=True)