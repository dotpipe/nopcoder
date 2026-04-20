class BehaviorModel:

    def classify(self, features):

        avg_gap = features.get("avg_gap", 0)
        ratios = features.get("ratios", {})
        repetition = features.get("repetition", 0)

        move = ratios.get("move", 0)
        avoid = ratios.get("avoid", 0)
        collect = ratios.get("collect", 0)

        # ---------------------------------
        # STYLE DETECTION
        # ---------------------------------
        if move > 0.6 and avg_gap < 0.3:
            return "aggressive"

        if avoid > 0.4:
            return "cautious"

        if collect > 0.4:
            return "explorer"

        if avg_gap > 1.0:
            return "hesitant"

        if repetition > 0.6:
            return "stuck"

        return "balanced"