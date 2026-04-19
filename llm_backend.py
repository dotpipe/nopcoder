import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


class LLMBackend:
    def __init__(self, model="gpt-4o-mini"):
        self.model = model

    def call(self, prompt):
        response = client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "You are a structured reasoning engine."},
                {"role": "user", "content": prompt}
            ]
        )

        return response.choices[0].message.content
