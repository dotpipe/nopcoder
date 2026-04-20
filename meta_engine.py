class MetaEngine:

    def __init__(self, llm):

        self.llm = llm

    def extract(self, data):

        prompt = f"""
You are a game abstraction engine.

Extract structured game rules from:

{data}

Return JSON:
- rules
- entities
- confidence
"""

        response = self.llm.generate(prompt)

        try:
            import json
            return json.loads(response)
        except:
            return {
                "rules": {},
                "entities": [],
                "confidence": 0.5
            }