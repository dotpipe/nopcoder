import requests


# =========================================================
# SINGLE MODEL WRAPPER
# =========================================================
class LLM:
    """
    Wrapper for a single LLM backend.
    """

    def __init__(self, config):
        self.provider = config.get("provider", "openai")
        self.model = config.get("model", "")
        self.api_key = config.get("api_key")

        # local endpoint (Ollama / llama.cpp / custom server)
        self.base_url = config.get(
            "base_url",
            "http://localhost:11434/api/generate"
        )

    # =====================================================
    # MAIN CALL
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


# =========================================================
# MULTI-MODEL ROUTER
# =========================================================
class LLMRouter:
    """
    Holds multiple LLM instances and routes calls by name.
    """

    def __init__(self, configs: dict):
        """
        configs example:
        {
            "gpt": {...},
            "local": {...}
        }
        """

        self.models = {}

        for name, cfg in configs.items():
            self.models[name] = LLM(cfg)

    # =====================================================
    # CALL A SPECIFIC MODEL
    # =====================================================
    def call(self, model_name, prompt, system=None):
        if model_name not in self.models:
            raise ValueError(f"Unknown model: {model_name}")

        return self.models[model_name].call(prompt, system)

    # =====================================================
    # LIST AVAILABLE MODELS
    # =====================================================
    def available(self):
        return list(self.models.keys())