from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_community.chat_models import ChatTongyi

parser = StrOutputParser()
model=ChatTongyi(model="qwen3-max")
prompt=PromptTemplate.from_template(
    "我邻居姓：{last_name},刚生了一个孩子刚生了{gender}，请起名，仅告知我名字无需其它内容。"
)

chain=prompt|model|parser

res:str=chain.invoke({"last_name": "李", "gender": "男孩"})
print(res)
print(type(res))