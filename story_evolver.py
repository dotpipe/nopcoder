class StoryEvolver:

    def __init__(self, llm):

        self.llm = llm

    def evolve(self, world_spec, metrics):

        prompt = f"""
You are evolving a live game world.

You MUST return JSON PATCH ONLY.

Current World:
{world_spec}

Metrics:
{metrics}

Rules:
- Do NOT break structure
- Only modify:
  - rules
  - entities
  - powerups
  - difficulty scaling
- Keep game playable
"""

        return self._parse(self.llm.generate(prompt))

    def _parse(self, text):

        import json

        try:
            return json.loads(text)
        except:
            return {}