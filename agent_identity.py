class AgentIdentity:
    """
    Persistent identity model for long-term coherence.
    """

    def __init__(self, name):

        self.name = name

        self.traits = {
            "curiosity": 0.5,
            "risk_tolerance": 0.5,
            "cooperation": 0.5
        }

        self.memory = []
        self.narrative = []

    # =====================================================
    # UPDATE IDENTITY FROM EXPERIENCE
    # =====================================================
    def update(self, event):

        self.memory.append(event)

        if len(self.memory) > 500:
            self.memory.pop(0)

        self._update_traits(event)
        self._update_narrative(event)

    # =====================================================
    # TRAIT EVOLUTION
    # =====================================================
    def _update_traits(self, event):

        reward = event.get("reward", 0)
        action = event.get("action")

        if action == "explore" and reward > 0:
            self.traits["curiosity"] += 0.01

        if reward < 0:
            self.traits["risk_tolerance"] -= 0.005

    # =====================================================
    # NARRATIVE COMPRESSION
    # =====================================================
    def _update_narrative(self, event):

        if event.get("importance", 0) > 0.7:

            summary = f"{self.name} experienced {event['action']} with outcome {event.get('reward',0)}"

            self.narrative.append(summary)

        if len(self.narrative) > 100:
            self.narrative = self.narrative[-100:]