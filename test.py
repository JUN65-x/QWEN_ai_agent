import openai
import os
from dotenv import load_dotenv
import requests  # 新增导入

# 加载 .env 文件中的 API Key
load_dotenv()
client = openai.OpenAI(api_key=os.getenv("QWEN_API_KEY"))

# 使用 DALL·E API 生成图像
response = client.images.generate(
    prompt="A cute dog",
    n=2,
    size="1024x1024")

# 下载并保存图像
for i, image in enumerate(response.data):
    url = image.url
    print(f"Image {i+1} URL: {url}")
    
    # 下载图像
    img_response = requests.get(url)
    if img_response.status_code == 200:
        with open(f"generated_image_{i+1}.png", "wb") as f:
            f.write(img_response.content)
        print(f"Image {i+1} saved as generated_image_{i+1}.png")
    else:
        print(f"Failed to download Image {i+1}")
