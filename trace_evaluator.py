class TraceEvaluator:
    def score_trace(self, trace):
        """
        Returns score 0–10 based on heuristics
        """

        if not trace:
            return 0.0

        score = 5.0  # baseline

        text = " ".join(trace).lower()

        # + clarity bonus
        if len(trace) >= 3:
            score += 1.0

        # + structured thinking signals
        if any(k in text for k in ["select", "choose", "because", "reject"]):
            score += 1.5

        # - vague reasoning penalty
        if any(k in text for k in ["maybe", "idk", "random", "??"]):
            score -= 2.0

        # - too short reasoning penalty
        if len(trace) < 2:
            score -= 2.0

        # clamp
        return max(0.0, min(score, 10.0))