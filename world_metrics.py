class WorldMetrics:

    def __init__(self):

        self.history = []

    def log(self, step_data):

        self.history.append(step_data)

    def summarize(self):

        if not self.history:
            return {}

        rewards = [
            sum(h["results"].values())
            for h in self.history[-10:]
        ]

        avg_reward = sum(rewards) / len(rewards)

        return {
            "avg_reward": avg_reward,
            "trend": rewards,
            "volatility": max(rewards) - min(rewards) if rewards else 0
        }