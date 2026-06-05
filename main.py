import requests
from bs4 import BeautifulSoup
from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

def summarize(text):
    response = client.chat.completions.create(
        model="qwen3:4b",
        messages=[
            {
                "role": "system",
                "content": """
                Summarize webpages.

                Return:
                1. TL;DR
                2. Key Points
                3. Main Topics
                """
            },
            {
                "role": "user",
                "content": text[:10000]
            }
        ]
    )

    return response.choices[0].message.content

   
url = input("Enter URL: ")
headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)

html = response.text

soup = BeautifulSoup(html, "html.parser")

text = soup.get_text(separator=" ", strip=True)

summary = summarize(text)

print(summary)