import requests


class LLM:
    """
    Unified LLM interface for your entire system.
    Swap backend without changing anything else.
    """

    def __init__(self, config=None):
        config = config or {}

        self.provider = config.get("provider", "openai")
        self.model = config.get("model", "gpt-4o-mini")

        # OpenAI-style API key (if used)
        self.api_key = config.get("api_key")

        # local endpoint (llama.cpp / ollama / custom server)
        self.base_url = config.get("base_url", "http://localhost:11434/api/generate")

    # =====================================================
    # MAIN CALL METHOD (USED BY EVERYTHING)
    # =====================================================
    def call(self, prompt, system=None, temperature=0.2):

        if self.provider == "openai":
            return self._openai(prompt, system, temperature)

        if self.provider == "local":
            return self._local(prompt)

        raise ValueError(f"Unknown provider: {self.provider}")

    # =====================================================
    # OPENAI BACKEND
    # =====================================================
    def _openai(self, prompt, system, temperature):
        from openai import OpenAI

        client = OpenAI(api_key=self.api_key)

        messages = []

        if system:
            messages.append({"role": "system", "content": system})

        messages.append({"role": "user", "content": prompt})

        response = client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=temperature
        )

        return response.choices[0].message.content.strip()

    # =====================================================
    # LOCAL BACKEND (OLLAMA / LLAMA.CPP)
    # =====================================================
    def _local(self, prompt):
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False
        }

        r = requests.post(self.base_url, json=payload)
        return r.json().get("response", "")