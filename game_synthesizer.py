import json

class GameSynthesizer:
    """
    Converts goals + IR traces into structured Game DSL specs.
    """

    def __init__(self, llm, game_dsl):

        self.llm = llm
        self.game_dsl = game_dsl

    # =====================================================
    # SYNTHESIZE GAME
    # =====================================================
    def synthesize(self, goal, ir_snapshot, world_snapshot):

        prompt = f"""
You are a game design synthesis engine.

Goal:
{goal}

IR Context:
{ir_snapshot}

World Context:
{world_snapshot}

TASK:
Generate a structured game definition.

RULES:
- output JSON only
- must include: name, objects, rules, win_condition
- no prose
"""

        raw = self.llm.call(prompt)

        spec = self._parse(raw)

        if self.game_dsl.validate(spec):
            self.game_dsl.define_game(spec["name"], spec)

        return spec

    # =====================================================
    # SAFE PARSER (bounded)
    # =====================================================
    def _parse(self, raw):

        try:
            import json
            return json.loads(raw)
        except:
            return {
                "name": "invalid_game",
                "objects": [],
                "rules": [],
                "win_condition": "false"
            }