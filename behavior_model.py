class BehaviorModel:

    def classify(self, features):

        ratios = features.get("ratios", {})
        avg_gap = features.get("avg_gap", 0)
        repetition = features.get("repetition", 0)

        move = ratios.get("move", 0)
        avoid = ratios.get("avoid", 0)
        collect = ratios.get("collect", 0)

        if move > 0.6 and avg_gap < 0.4:
            return "aggressive"

        if avoid > 0.4:
            return "cautious"

        if collect > 0.4:
            return "explorer"

        if repetition > 0.7:
            return "stuck"

        return "balanced"