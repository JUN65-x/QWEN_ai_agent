from langchain_core.output_parsers import StrOutputParser,JsonOutputParser
from langchain_community.chat_models import ChatTongyi
from langchain_core.prompts import PromptTemplate

#创建所需解析器
str_parser=StrOutputParser()
json_parser=JsonOutputParser()

#创建模型
model = ChatTongyi(model="qwen3-max")

#第一个提示词模板
first_prompt=PromptTemplate.from_template(
    "我邻居姓：{lastname}，刚生了{gender}，请帮忙起名字，"
    "并封装为JSON格式返回给我。要求key是name，value就是你起的名字，请严格遵守格式要求。"
)

#第二个提示词模板
second_prompt=PromptTemplate.from_template(
    "姓名：{name},请告诉我这个名字的含义是什么？只需要告诉我含义，不要其它内容。"
)

#创建链条
chain = first_prompt|model|json_parser|second_prompt|model|str_parser

for chunk in chain.stream({"lastname":"王","gender":"女孩"}):
    print(chunk,end="",flush=True)
