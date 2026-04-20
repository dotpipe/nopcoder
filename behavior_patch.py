class BehaviorPatch:

    def generate(self, style):

        if style == "aggressive":
            return {
                "rules": {"entropy_increases_over_time": True}
            }

        if style == "cautious":
            return {
                "powerups": [
                    {"name": "shield", "effect": {"stability": 0.5}}
                ]
            }

        if style == "explorer":
            return {
                "powerups": [
                    {"name": "reward_boost", "effect": {"reward": 0.4}}
                ]
            }

        if style == "stuck":
            return {
                "powerups": [
                    {"name": "escape_boost", "effect": {"reward": 0.8}}
                ]
            }

        return {}