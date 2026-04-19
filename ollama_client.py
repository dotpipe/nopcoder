import requests


class OllamaClient:
    def __init__(self, model="codegemma:7b", host="http://localhost:11434"):
        self.model = model
        self.host = host

    def call(self, prompt):
        r = requests.post(
            f"{self.host}/api/generate",
            json={
                "model": self.model,
                "prompt": prompt,
                "stream": False
            }
        )

        return r.json()["response"]