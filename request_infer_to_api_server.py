import base64
from openai import OpenAI

def encode_image(image_path):
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")

def main():
    client = OpenAI(
        base_url="http://localhost:8000/v1",
        api_key="dummy"
    )

    base64_image = encode_image("sample.jpg")

    response = client.chat.completions.create(
        model="Qwen/Qwen2.5-VL-7B-Instruct",
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{base64_image}"
                        },
                    },
                    {
                        "type": "text",
                        "text": "อ่านข้อความทั้งหมดในภาพนี้ให้หน่อย",
                    },
                ],
            }
        ],
        temperature=0.0,
        max_tokens=512,
    )

    print(response.choices[0].message.content)

if __name__ == "__main__":
    main()