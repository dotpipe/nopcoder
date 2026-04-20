class IntentToPatch:

    def generate(self, intent):

        if intent == "challenge":

            return {
                "rules": {"entropy_increases_over_time": True},
                "entities": [{"type": "enemy", "name": "aggressive_wisp"}]
            }

        elif intent == "safety":

            return {
                "rules": {"entropy_increases_over_time": False},
                "powerups": [{"name": "shield", "effect": {"stability": 0.5}}]
            }

        elif intent == "progression":

            return {
                "powerups": [{"name": "reward_boost", "effect": {"reward": 0.5}}]
            }

        return {}