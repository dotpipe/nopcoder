class BehaviorToPatch:

    def generate(self, style):

        if style == "aggressive":
            return {
                "entities": [{"type": "enemy", "name": "hunter"}],
                "rules": {"entropy_increases_over_time": True}
            }

        if style == "cautious":
            return {
                "powerups": [{"name": "shield", "effect": {"stability": 0.4}}]
            }

        if style == "explorer":
            return {
                "powerups": [{"name": "bonus_loot", "effect": {"reward": 0.5}}]
            }

        if style == "hesitant":
            return {
                "rules": {"entropy_increases_over_time": False}
            }

        if style == "stuck":
            return {
                "powerups": [{"name": "escape_boost", "effect": {"reward": 0.8}}]
            }

        return {}