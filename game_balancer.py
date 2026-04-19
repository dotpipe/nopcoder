class GameBalancer:

    def __init__(self, llm):
        self.llm = llm

    def analyze(self, game, stats):

        prompt = f"""
Analyze game balance:

Game:
{game}

Stats:
{stats}

Return JSON:
{{
  "is_unbalanced": true/false,
  "fixes": []
}}
"""

        return self.llm.call(prompt)

class GameMetrics:

    def compute(self, events, rewards):

        if not rewards:
            return {
                "avg_score": 0,
                "dominance": 0,
                "entropy": 0
            }

        values = list(rewards.values())

        return {
            "avg_score": sum(values) / max(1, len(values)),
            "dominance": max(values),
            "entropy": len(set(values))
        }