class GameTrainer:

    def __init__(self, model_router):
        self.model_router = model_router

    def train(self, game, player, agents):

        total_rewards = {a.name: 0.0 for a in agents}
        all_events = []

        for _ in range(10):

            events, rewards = player.step(game, agents)

            all_events.extend(events)

            for k, v in rewards.items():
                total_rewards[k] += v

        return all_events, total_rewards