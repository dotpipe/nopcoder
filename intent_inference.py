class IntentInference:

    def infer(self, summary):

        total = sum(summary.values()) + 1e-5

        move_ratio = summary["move"] / total
        avoid_ratio = summary["avoid"] / total
        collect_ratio = summary["collect"] / total

        # -----------------------------
        # DETERMINE INTENT
        # -----------------------------
        if move_ratio > 0.5:
            return "challenge"

        if avoid_ratio > 0.4:
            return "safety"

        if collect_ratio > 0.4:
            return "progression"

        return "neutral"