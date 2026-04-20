class GameBuilder:

    def __init__(self, controller):

        self.controller = controller

    # ---------------------------------
    # BUILD WORLD FROM STORY
    # ---------------------------------
    def build(self, spec):

        self.controller.world_spec = spec

        # POWERUPS
        for p in spec.get("powerups", []):

            self.controller.powerups.add(
                p["name"],
                p.get("effect", {}),
                duration=10.0
            )

        # ENTITIES
        self.controller.entities = spec.get("entities", [])

    # ---------------------------------
    # APPLY RULES EACH STEP
    # ---------------------------------
    def apply_rules(self, signals):

        rules = self.controller.world_spec.get("rules", {})

        if rules.get("entropy_increases_over_time"):

            signals["entropy"] = signals.get("entropy", 0.3) + 0.01

        return signals