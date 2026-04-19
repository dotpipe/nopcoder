class GameMutator:
    """
    Allows controlled runtime modification of game rules.
    """

    def __init__(self, llm):

        self.llm = llm

    # =====================================================
    # PROPOSE CHANGE
    # =====================================================
    def propose(self, game_state, event):

        prompt = f"""
You are a game mutation system.

Current game state:
{game_state}

Event:
{event}

TASK:
Propose a SAFE modification to improve gameplay.

Return JSON only:
- add_rule
- remove_rule
- adjust_parameter
"""

        return self.llm.call(prompt)