# from config import OPENAI_API_KEY
# from openai import OpenAI
#
# client = OpenAI(
#     api_key=OPENAI_API_KEY,
#     base_url="https://api.deepseek.com")
#
# response = client.chat.completions.create(
#     model="deepseek-chat",
#     messages=[
#         {"role": "system", "content": "You are a helpful assistant"}, # 提示词角色
#         {"role": "user", "content": "Hello"}, # 用户输入的对话
#     ],
#     stream=False # 非流式输出, 只会等语句全部生成才返回
# )
#
# print(response.choices[0].message.content)

from config import OPENAI_API_KEY
from openai import OpenAI

client = OpenAI(
    api_key=OPENAI_API_KEY,
    base_url="https://api.deepseek.com",
)

response = client.chat.completions.create(
    model="deepseek-chat",
    messages=[
        {"role": "system", "content": "You are a helpful assistant"},  # 提示词角色
        {"role": "user", "content": "Hello"},  # 用户输入的对话
    ],
    stream=True,  # 开启流式输出
)

for chunk in response:
    delta = chunk.choices[0].delta.content
    if delta:
        print(delta, end="", flush=True)

print()  # 最后补换行