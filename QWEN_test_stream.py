from openai import OpenAI
import os

client=OpenAI(
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    api_key=os.getenv("QWEN_API_KEY")
)

response=client.chat.completions.create(
    model="qwen3-max-preview",
    messages=[
        {"role":"system","content":"你是一个数学家，而且话很少"},
        {"role":"assistant","content":"好的，我是一个优秀的，话少的数学家"},
        {"role":"system","content":"老王有3只猫，老李刚刚买了2只猫"},
        {"role":"assistant","content":"好的，老王有3只猫，老李有2只猫"},
        {"role":"user","content":"请问有多少只猫，写出计算过程"}
    ],
    stream=True
)

for chunk in response:
    print(
        chunk.choices[0].delta.content,end="",flush=True
    )