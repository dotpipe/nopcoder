class AgentController:
    """
    Minimal decision + action handler.
    """

    def decide(self, agent, perception):

        goals = agent.state.get("goals", [])

        if "restore_energy" in goals:
            if perception.get("energy", 1.0) < 0.5:
                return "move"

        if "explore_environment" in goals:
            return "explore"

        return "idle"

    def act(self, agent, action):

        agent.state["last_action"] = action