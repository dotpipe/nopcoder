class LiveAdaptation:

    def __init__(self):

        self.strategy_weights = {}

    # -----------------------------
    # INCREASE / DECREASE WEIGHTS
    # -----------------------------
    def update(self, strategy_id, reward):

        if strategy_id is None:
            return

        if strategy_id not in self.strategy_weights:
            self.strategy_weights[strategy_id] = 0.0

        self.strategy_weights[strategy_id] += reward * 0.1

    # -----------------------------
    # BIASED SELECTION
    # -----------------------------
    def bias(self, strategies):

        if not strategies:
            return None

        def score(s):

            base = s.get("strength", 0.0)
            bias = self.strategy_weights.get(s.get("id"), 0.0)

            return base + bias

        return max(strategies, key=score)