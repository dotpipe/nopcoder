import json
import subprocess


class LLMDungeonDirector:

    def __init__(self, model="codegemma:7b"):
        self.model = model

    def decide(self, game_state):

        prompt = f"""
You are a Doom-style FPS dungeon director.

You control pacing, difficulty, and encounter design.

Return ONLY valid JSON.

GAME STATE:
{json.dumps(game_state)}

OUTPUT FORMAT:
{{
  "difficulty_delta": float,
  "spawn_bias": "ambush|neutral|swarm",
  "room_density": float,
  "exit_threshold": float,
  "enemy_speed": float,
  "notes": "short reason"
}}
"""

        try:
            result = subprocess.run(
                ["ollama", "run", self.model],
                input=prompt.encode(),
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE
            )

            text = result.stdout.decode("utf-8")

            return json.loads(text)

        except Exception:
            # safe fallback if model fails
            return {
                "difficulty_delta": 0.05,
                "spawn_bias": "neutral",
                "room_density": 0.25,
                "exit_threshold": 120,
                "enemy_speed": 1.0,
                "notes": "fallback"
            }