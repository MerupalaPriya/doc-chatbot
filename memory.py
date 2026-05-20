from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(

    base_url="https://openrouter.ai/api/v1",

    api_key=os.getenv("OPENROUTER_API_KEY")
)

def generate_answer(question, chunks):

    context = "\n".join(chunks)

    prompt = f"""
You are a document assistant.

ONLY answer from the provided context.

If answer is not found, say:
'I could not find this information in the uploaded document.'

Context:
{context}

Question:
{question}
"""

    response = client.chat.completions.create(

        model="openrouter/auto",

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content