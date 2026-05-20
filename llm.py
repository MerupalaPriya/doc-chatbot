from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAIAPIKEYSHOULDBEHERE"))

def generate_answer(question, chunks):

    context = "\n".join(chunks)

    prompt = f"""
You are a document assistant.

ONLY answer from the context.

If answer is not found, say:
'I could not find this information in the uploaded document.'

Context:
{context}

Question:
{question}
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content
