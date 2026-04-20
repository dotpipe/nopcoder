class FeatureExtractor:

    def extract(self, actions):

        if not actions:
            return {}

        counts = {}
        gaps = []

        for i, a in enumerate(actions):

            act = a["action"]
            counts[act] = counts.get(act, 0) + 1

            if i > 0:
                gaps.append(a["time"] - actions[i-1]["time"])

        total = sum(counts.values()) + 1e-5

        return {
            "ratios": {k: v / total for k, v in counts.items()},
            "avg_gap": sum(gaps) / len(gaps) if gaps else 0,
            "repetition": max(counts.values()) / total
        }