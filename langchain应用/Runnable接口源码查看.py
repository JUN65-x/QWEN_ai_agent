from langchain_core.prompts import PromptTemplate
from langchain_community.llms.tongyi import Tongyi

prompt=PromptTemplate.from_template("你是一个AI助手")
model=Tongyi(model="qwen-max")

chain = prompt|model
result = chain.invoke({})
print("Invoke result:", result)
for chunk in chain.stream({}):
    print(chunk, end="", flush=True)
print()
print(type(chain))

