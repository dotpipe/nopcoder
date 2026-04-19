class WorldModel:
    """
    Predicts future world states without executing them.
    """

    def __init__(self, world_snapshot):

        self.snapshot = world_snapshot

    # =====================================================
    # SIMULATE ACTION
    # =====================================================
    def simulate(self, state, action):

        new_state = state.copy()

        # lightweight predictive heuristics (replace later with learned model)

        if action == "move":
            new_state["energy"] = state.get("energy", 1.0) - 0.05

        elif action == "interact":
            new_state["energy"] = state.get("energy", 1.0) - 0.1

        elif action == "idle":
            new_state["energy"] = state.get("energy", 1.0) + 0.01

        return new_state

    # =====================================================
    # ROLL OUT FUTURE PATH
    # =====================================================
    def rollout(self, state, action_sequence):

        current = state

        trajectory = [current]

        for action in action_sequence:

            current = self.simulate(current, action)
            trajectory.append(current)

        return trajectory