class FeedbackLoop:
    """
    Connects rendering → perception → cognition.
    """

    def __init__(self, agents):

        self.agents = agents

    # =====================================================
    # UPDATE AGENTS FROM WORLD VIEW
    # =====================================================
    def update(self, perception):

        for agent in self.agents.values():

            agent.state["perception"] = perception

    # =====================================================
    # APPLY ACTION RESULTS BACK INTO WORLD MEMORY
    # =====================================================
    def log_actions(self, agent_actions):

        for agent, action in agent_actions.items():

            agent.state["last_action"] = action