class GameCompiler:
    """
    Converts agent actions into interactive game rules.
    """

    def __init__(self):

        self.rules = {}

    # =====================================================
    # REGISTER ACTION RULES
    # =====================================================
    def compile(self, agent_actions):

        for action in agent_actions:

            if action == "move":
                self.rules[action] = {
                    "type": "transform",
                    "effect": "position_change"
                }

            elif action == "interact":
                self.rules[action] = {
                    "type": "interaction",
                    "effect": "energy_transfer"
                }

        return self.rules