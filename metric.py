class MetricsMock:

    def __init__(self):

        self.data = []

    def log(self, item):

        self.data.append(item)

        if len(self.data) > 100:
            self.data.pop(0)

    def summarize(self):

        if not self.data:
            return {}

        rewards = []

        for d in self.data:
            if "results" in d:
                rewards.append(sum(d["results"].values()))

        avg = sum(rewards) / len(rewards) if rewards else 0

        return {
            "avg_reward": avg,
            "steps": len(self.data)
        }