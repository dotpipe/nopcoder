class StrategyRouter:
    """
    Selects best strategy based on context match.
    """

    def __init__(self, abstraction_engine):

        self.abstraction_engine = abstraction_engine

    # =====================================================
    # SELECT STRATEGY
    # =====================================================
    def select(self, perception):

        strategies = self.abstraction_engine.get_strategies()

        if not strategies:
            return {}

        # softmax-like weighting via strength
        ranked = sorted(
            strategies,
            key=lambda s: s.get("strength", 0.0),
            reverse=True
        )

        return ranked[0]

    # =====================================================
    # SIMPLE MATCH SCORE
    # =====================================================
    def _match(self, pattern, state):

        score = 0

        for k in pattern:

            if k in state and pattern[k] == state[k]:
                score += 1

        return score