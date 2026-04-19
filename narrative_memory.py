class NarrativeMemory:
    """
    Long-term compressed agent history.
    """

    def __init__(self):

        self.global_narratives = {}

    # =====================================================
    # STORE NARRATIVE
    # =====================================================
    def store(self, agent_id, narrative):

        if agent_id not in self.global_narratives:
            self.global_narratives[agent_id] = []

        self.global_narratives[agent_id].extend(narrative)

        if len(self.global_narratives[agent_id]) > 300:
            self.global_narratives[agent_id] = self.global_narratives[agent_id][-300:]

    # =====================================================
    # RETRIEVE CONTEXT
    # =====================================================
    def get_context(self, agent_id):

        return self.global_narratives.get(agent_id, [])