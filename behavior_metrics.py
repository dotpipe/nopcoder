class BehaviorMetrics:

    def __init__(self):

        self.history = []

    def log_step(self, step_data):

        self.history.append(step_data)

    # =====================================================
    # BASIC SIGNALS
    # =====================================================

    def reward_trend(self):

        values = [
            sum(r["results"].values()) / len(r["results"])
            for r in self.history
            if r.get("results")
        ]

        return values

    def stability(self):

        values = self.reward_trend()

        if len(values) < 2:
            return 1.0

        diffs = [
            abs(values[i] - values[i - 1])
            for i in range(1, len(values))
        ]

        return sum(diffs) / len(diffs)

    def entropy(self):

        import random
        return random.uniform(0.2, 0.5)  # placeholder signal model