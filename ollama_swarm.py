import requests
import random


class OllamaSwarm:
    """
    Turns multiple Ollama models into a swarm of opcode workers.
    Each model has a role in the evolution pipeline.
    """

    def __init__(self, base_url="http://localhost:11434"):
        self.base_url = base_url

        # swarm roles (can map to same or different models)
        self.roles = {
            "generator": "llama3",
            "mutator": "mistral",
            "validator": "llama3",
            "optimizer": "phi"
        }

    # =====================================================
    # CORE CALL
    # =====================================================
    def call(self, model, prompt):
        r = requests.post(
            f"{self.base_url}/api/generate",
            json={
                "model": model,
                "prompt": prompt,
                "stream": False
            }
        )
        return r.json().get("response", "")

    # =====================================================
    # 1. GENERATE OPCODE
    # =====================================================
    def generate(self, opcode, language):
        prompt = f"""
Generate a correct implementation of this opcode.

Opcode: {opcode}
Language: {language}

Return ONLY code.
"""

        return self.call(self.roles["generator"], prompt)

    # =====================================================
    # 2. MUTATE OPCODE (variations / improvements)
    # =====================================================
    def mutate(self, code, language):
        prompt = f"""
Mutate and improve this opcode implementation.

Keep correctness. Improve clarity or performance.

Language: {language}

Code:
{code}

Return ONLY mutated code.
"""

        return self.call(self.roles["mutator"], prompt)

    # =====================================================
    # 3. VALIDATE CODE
    # =====================================================
    def validate(self, code, language):
        prompt = f"""
Check correctness of this code.

Return ONLY:
- "valid"
- or explanation of failure

Language: {language}

Code:
{code}
"""

        return self.call(self.roles["validator"], prompt)

    # =====================================================
    # 4. OPTIMIZE FINAL VERSION
    # =====================================================
    def optimize(self, code, language):
        prompt = f"""
Optimize this code for best performance and clarity.

Language: {language}

Code:
{code}

Return ONLY optimized code.
"""

        return self.call(self.roles["optimizer"], prompt)