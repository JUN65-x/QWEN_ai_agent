from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder
from langchain_community.chat_models.tongyi import ChatTongyi

chat_prompt_template = ChatPromptTemplate.from_messages(
    [
        ("system","你是我的人工智能助手，协助我解答问题"),
        MessagesPlaceholder("history"),
        ("human","请告诉我，地球的半径是多少？"),
    ]
)

history_data=[
    ("human","请告诉我，太阳的半径是多少？"),
    ("ai","太阳的半径是696340公里。"),
    ("human","请告诉我，月亮的半径是多少？"),
    ("ai","月亮的半径是1737.4公里。"),
]

prompt_text=chat_prompt_template.invoke(input={"history":history_data}).to_string()

model=ChatTongyi(model="qwen3-max")

res=model.invoke(input=prompt_text)

print(res.content,type(res))