import requests
import time
from ollama_client import OllamaClient

class LLM:
    """
    Wrapper for a single LLM backend with fault tolerance.
    """

    def __init__(self, config):
        self.provider = config.get("provider", "openai")
        self.model = config.get("model", "")
        self.api_key = config.get("api_key")

        self.base_url = config.get(
            "base_url",
            "http://localhost:11434/api/generate"
        )

        self.client = None

        # lazy init for OpenAI
        if self.provider == "openai":
            try:
                from openai import OpenAI
                self.client = OpenAI(api_key=self.api_key)
            except Exception:
                self.client = None

    # =====================================================
    # MAIN CALL
    # =====================================================
    def call(self, prompt, system=None, temperature=0.2):

        try:
            if self.provider == "openai":
                return self._openai(prompt, system, temperature)

            if self.provider == "local":
                return self._local(prompt)

        except Exception as e:
            return f"[LLM ERROR] {str(e)}"

        return ""

    # =====================================================
    # OPENAI BACKEND
    # =====================================================
    def _openai(self, prompt, system, temperature):

        if not self.client:
            return "[ERROR] OpenAI client not initialized"

        messages = []

        if system:
            messages.append({"role": "system", "content": system})

        messages.append({"role": "user", "content": prompt})

        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=temperature
        )

        return response.choices[0].message.content.strip()

    # =====================================================
    # LOCAL BACKEND
    # =====================================================
    def _local(self, prompt):

        try:
            r = requests.post(
                self.base_url,
                json={
                    "model": self.model,
                    "prompt": prompt,
                    "stream": False
                },
                timeout=30
            )

            data = r.json()
            return data.get("response", "")

        except Exception as e:
            return f"[LOCAL ERROR] {str(e)}"


# =========================================================
# MULTI-MODEL ROUTER
# =========================================================
class LLMRouter:
    """
    Routes calls across multiple models with fallback support.
    """

    def __init__(self, config):
        self.models = {}

        for name, cfg in config.items():
            if cfg["provider"] == "ollama":
                self.models[name] = OllamaClient(cfg["model"])

    # =====================================================
    # CALL WITH FALLBACK
    # =====================================================
    def call(self, model_name, prompt, system=None):

        if model_name not in self.models:
            raise ValueError(f"Unknown model: {model_name}")

        result = self.models[model_name].call(prompt, system)

        # fallback if error detected
        if isinstance(result, str) and result.startswith("["):

            for alt_name, model in self.models.items():
                if alt_name == model_name:
                    continue

                alt_result = model.call(prompt, system)

                if alt_result and not alt_result.startswith("["):
                    return alt_result

        return result
    
    # =====================================================
    # LIST MODELS
    # =====================================================
    def available(self):
        return list(self.models.keys())