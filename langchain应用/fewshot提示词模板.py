from langchain_core.prompts import PromptTemplate,FewShotPromptTemplate
from langchain_community.llms.tongyi import Tongyi

#示例的模板
example_template = PromptTemplate.from_template(
    "单词：{word},反义词：{antonym}"
)

#准备示例 按要求list内部是字典
example_data=[
    {"word":"高兴","antonym":"难过"},
    {"word":"大","antonym":"小"},
]

few_shot_template = FewShotPromptTemplate(
    example_prompt=example_template,
    examples=example_data,
    prefix="告知我单词的反义词，我提供如下的示例：",
    suffix="基于前面的示例告知我，{input_word}的反义词是？",
    input_variables=["input_word"] #声明在前缀或后缀中所需注入的变量名

)

prompt_text=few_shot_template.invoke(input={"input_word":"快乐"}).to_string()

model=Tongyi(model="qwen-max")

res=model.stream(input=prompt_text)
for chunk in res:
    print(chunk,end="",flush=True)
