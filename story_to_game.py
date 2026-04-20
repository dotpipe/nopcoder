class StoryToGame:

    def __init__(self, llm):

        self.llm = llm

    # ---------------------------------
    # GENERATE GAME SPEC
    # ---------------------------------
    def generate(self, prompt):

        structured_prompt = f"""
You are a game designer AI.

Return ONLY valid JSON.

Create:
- title
- theme
- goal
- entities (enemies, objects)
- rules (simple boolean or numeric modifiers)
- powerups

Prompt:
{prompt}
"""

        response = self.llm.generate(structured_prompt)

        return self._parse(response)

    # ---------------------------------
    # SAFE PARSER
    # ---------------------------------
    def _parse(self, text):

        import json

        try:
            return json.loads(text)
        except:
            return {
                "title": "fallback_world",
                "entities": [],
                "rules": {},
                "powerups": []
            }