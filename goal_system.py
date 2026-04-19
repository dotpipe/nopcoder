import random


class GoalSystem:
    """
    Generates and maintains autonomous but bounded goals.
    """

    def __init__(self):

        self.goal_memory = []
        self.active_goals = []

        # base instinct set (safe anchor goals)
        self.base_goals = [
            "maintain_energy",
            "explore_environment",
            "reduce_risk"
        ]

    # =====================================================
    # GENERATE NEW GOALS
    # =====================================================
    def generate_goals(self, world_state, agent_state):

        candidates = []

        # heuristic synthesis from state
        if agent_state.get("energy", 1.0) < 0.4:
            candidates.append("restore_energy")

        if world_state.get("entropy", 0.5) > 0.7:
            candidates.append("stabilize_environment")

        if random.random() < 0.3:
            candidates.append(random.choice(self.base_goals))

        return candidates

    # =====================================================
    # SCORE GOALS
    # =====================================================
    def score_goal(self, goal, world_state, agent_state):

        score = 0.0

        if goal == "restore_energy":
            score += (1.0 - agent_state.get("energy", 1.0))

        if goal == "stabilize_environment":
            score += world_state.get("entropy", 0.5)

        if goal in self.base_goals:
            score += 0.3

        return score

    # =====================================================
    # SELECT ACTIVE GOALS
    # =====================================================
    def update(self, world_state, agent_state):

        candidates = self.generate_goals(world_state, agent_state)

        scored = []

        for g in candidates:

            score = self.score_goal(g, world_state, agent_state)
            scored.append((g, score))

        scored.sort(key=lambda x: x[1], reverse=True)

        self.active_goals = [g for g, _ in scored[:2]]

        self.goal_memory.extend(scored)

        if len(self.goal_memory) > 500:
            self.goal_memory.pop(0)

    # =====================================================
    # GET CURRENT GOALS
    # =====================================================
    def get_goals(self):

        return self.active_goals