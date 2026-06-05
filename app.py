import gradio as gr
import requests
from bs4 import BeautifulSoup
from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

def summarize_url(url, summary_type, model):

    try:
        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        text = soup.get_text(separator=" ", strip=True)

        # Reading Time
        word_count = len(text.split())
        reading_time = max(1, round(word_count / 200))

        prompt = f"""
You are an expert research assistant.

Create a {summary_type} summary of the webpage.

Format the response using markdown:

# TL;DR
Provide a concise overview.

# Key Points
Provide important bullet points.

# Main Topics
List the major topics discussed.

# Important Takeaways
List the most useful insights.
"""

        result = client.chat.completions.create(
            model=model,
            messages=[
                {
                    "role": "system",
                    "content": prompt
                },
                {
                    "role": "user",
                    "content": text[:8000]
                }
            ]
        )

        summary = result.choices[0].message.content

        return f"{reading_time} min", summary

    except Exception as e:
        return "Error", f"❌ {str(e)}"


demo = gr.Interface(
    fn=summarize_url,
    inputs=[
        gr.Textbox(
            label="Website URL",
            placeholder="https://example.com"
        ),
        gr.Dropdown(
            choices=["Short", "Detailed", "Bullet Points"],
            value="Detailed",
            label="Summary Type"
        ),
        gr.Dropdown(
            choices=["qwen3:4b", "llama3.2"],
            value="qwen3:4b",
            label="Model"
        )
    ],
    outputs=[
        gr.Textbox(label="📖 Estimated Reading Time"),
        gr.Markdown(label="📝 Summary")
    ],
    title="🌐 QuickSummary AI",
    description="""
Paste any article URL and get an AI-generated summary using a local Ollama model.
"""
)

demo.launch()