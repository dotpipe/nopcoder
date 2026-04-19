class CulturalLayer:
    """
    Shared behavioral memory across agents.
    """

    def __init__(self):

        self.shared_strategies = []
        self.norms = {}

    # =====================================================
    # UPDATE CULTURE
    # =====================================================
    def update(self, agent_strategies):

        for s in agent_strategies:

            if s not in self.shared_strategies:
                self.shared_strategies.append(s)

        if len(self.shared_strategies) > 100:
            self.shared_strategies = self.shared_strategies[-100:]

    # =====================================================
    # GET CULTURE GUIDANCE
    # =====================================================
    def get_guidance(self):

        return self.shared_strategies[-10:]