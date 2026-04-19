class StructuredGameMutator:

    def __init__(self, llm):
        self.llm = llm

    def mutate(self, game, signals):

        mutations = {}

        # -------------------------
        # RULES
        # -------------------------
        if signals["rules"]["reset_count"] > 3:

            mutations["rules"] = {
                "add_rule": "reduce_reset_frequency"
            }

        # -------------------------
        # STATE
        # -------------------------
        if signals["state"]["dominance"] > 5:

            mutations["state"] = {
                "adjust_parameter": {"difficulty": 1.2}
            }

        # -------------------------
        # TERRITORY
        # -------------------------
        if signals["territory"]["movement_events"] < 2:

            mutations["territory"] = {
                "add_rule": "expand_play_area"
            }

        # -------------------------
        # CONDITIONS
        # -------------------------
        if signals["conditions"]["spread"] > 10:

            mutations["conditions"] = {
                "adjust_parameter": {"win_threshold": 1.5}
            }

        return mutations