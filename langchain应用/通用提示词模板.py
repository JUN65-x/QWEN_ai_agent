from langchain_core.prompts import PromptTemplate
from langchain_community.llms.tongyi import Tongyi

prompt_template = PromptTemplate.from_template(
    "我的邻居姓{lastname},刚刚生了{gender}，请帮我起个名字"
)

model=Tongyi(model="qwen-max")

prompt_text=prompt_template.format(lastname="张",gender="男")

res = model.invoke(input=prompt_text)
print(res)