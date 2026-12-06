import base64
import os
import requests

file_path = r"C:\Users\admin\Desktop\支付宝支付.jpg"

with open(file_path, "rb") as file:
    data = file.read()
    base64_picture = base64.b64encode(data).decode("ascii")
image_url = f"data:image/jpeg;base64,{base64_picture}"
url = "https://open.bigmodel.cn/api/paas/v4/chat/completions"

payload = {
    "model": "glm-4v-flash",
    "stream": False,
    "thinking": {
        "type": "enabled",
        "clear_thinking": True
    },
    "reasoning_effort": "max",
    "do_sample": True,
    "temperature": 1,
    "top_p": 0.95,
    "messages": [
        {
            "role": "user",
            "content": [
                {
                    "type": "image_url",
                    "image_url": {"url": image_url}
                },
                {
                    "type": "text",
                    "text": "帮我分析一下，支付的平台、支付费用的用途、支付金额。 要求：输出内容需要简介"
                }
            ]
        }
    ]
}
headers = {
    "Authorization": "Bearer 779c3f81b3c9415289ca9752dc5bdf97.DYtwCTmOkNTLDQq1",
    "Content-Type": "application/json"
}

response = requests.post(url, json=payload, headers=headers)

print(response.text)
