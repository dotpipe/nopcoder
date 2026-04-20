import json
import subprocess
import re


class LLMWorldController:

    def __init__(self, model="codegemma:7b"):

        self.model = model

    # ---------------------------------
    # SAFE JSON EXTRACTION
    # ---------------------------------
    def _extract_json(self, text):

        try:
            # remove markdown blocks if present
            text = text.strip()

            # extract first JSON block
            match = re.search(r"\{.*\}", text, re.DOTALL)

            if not match:
                return {}

            return json.loads(match.group(0))

        except Exception:
            return {}

    # ---------------------------------
    # ASK LLM FOR WORLD PATCH
    # ---------------------------------
    def generate_patch(self, world_spec, metrics, behavior):

        prompt = f"""
You are a game world director.

Return ONLY valid JSON (no explanation, no markdown).

Rules:
- ONLY output JSON
- NO backticks
- NO commentary

Allowed keys:
- rules
- entities
- powerups

Current world:
{json.dumps(world_spec)}

Metrics:
{json.dumps(metrics)}

Player behavior:
{json.dumps(behavior)}

Output format:
{{
  "rules": {{}},
  "entities": [],
  "powerups": []
}}
"""

        try:
            result = subprocess.run(
                ["ollama", "run", self.model],
                input=prompt.encode("utf-8"),
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE
            )

            text = result.stdout.decode("utf-8")

            return self._extract_json(text)

        except Exception:
            return {}