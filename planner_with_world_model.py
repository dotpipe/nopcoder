class PredictivePlanner:
    """
    Chooses actions based on simulated futures.
    """

    def __init__(self, world_model):

        self.world_model = world_model

    # =====================================================
    # EVALUATE ACTIONS
    # =====================================================
    def evaluate_action(self, state, action):

        future = self.world_model.simulate(state, action)

        # simple utility function
        score = future.get("energy", 0)

        return score

    # =====================================================
    # PICK BEST ACTION
    # =====================================================
    def plan(self, state, actions):

        best_action = None
        best_score = -1

        for a in actions:

            score = self.evaluate_action(state, a)

            if score > best_score:
                best_score = score
                best_action = a

        return best_action