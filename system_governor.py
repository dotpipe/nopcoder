class SystemGovernor:
    """
    Enforces bounded evolution constraints.
    Prevents runaway feedback loops in the system.
    """

    def __init__(self):
        self.history = []
        self.max_history = 50

        self.entropy_limit = 0.75
        self.collapse_threshold = 0.15

    # -------------------------------------------------
    def observe(self, state):
        """
        state = {
            "scores": {...},
            "winner": str,
            "model_choices": {...}
        }
        """

        self.history.append(state)

        if len(self.history) > self.max_history:
            self.history.pop(0)

    # -------------------------------------------------
    def entropy(self):
        """
        Measures system diversity (very simplified proxy)
        """

        if not self.history:
            return 0.0

        winners = [h.get("winner") for h in self.history]
        unique = len(set(winners))

        return unique / len(winners)

    # -------------------------------------------------
    def is_unstable(self):
        e = self.entropy()

        return e < self.collapse_threshold or e > self.entropy_limit

    # -------------------------------------------------
    def should_throttle_learning(self):
        """
        Prevents feedback amplification during instability.
        """
        return self.is_unstable()