import openai
import os
import requests

# 检查 API Key
api_key = os.getenv("OPENAI_API_KEY")
print(f"API Key 长度: {len(api_key) if api_key else 0}")
print(f"API Key 前10个字符: {api_key[:10] if api_key else 'None'}...")

# 初始化客户端
client = openai.OpenAI(api_key=api_key)

print("\n正在调用 DALL·E API...")

try:
    # 使用 DALL·E API 生成图像
    response = client.images.generate(
        prompt="A cute dog",
        n=2,
        size="1024x1024"
    )
    
    print(f"\nAPI 响应成功!")
    print(f"返回的数据数量: {len(response.data)}")
    
    # 下载并保存图像
    for i, image in enumerate(response.data):
        url = image.url
        print(f"\nImage {i+1} URL: {url}")
        
        # 下载图像
        print(f"正在下载 Image {i+1}...")
        img_response = requests.get(url)
        
        if img_response.status_code == 200:
            filename = f"generated_image_{i+1}.png"
            with open(filename, "wb") as f:
                f.write(img_response.content)
            print(f"Image {i+1} saved as {filename}")
            print(f"文件大小: {len(img_response.content)} bytes")
        else:
            print(f"Failed to download Image {i+1}, 状态码: {img_response.status_code}")
            
except Exception as e:
    print(f"\n发生错误: {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()
