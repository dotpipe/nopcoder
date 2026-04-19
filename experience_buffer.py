class ExperienceBuffer:
    """
    Stores transitions for learning + abstraction.
    """

    def __init__(self, max_size=1000):

        self.buffer = []
        self.max_size = max_size

    # =====================================================
    # STORE EXPERIENCE
    # =====================================================
    def add(self, state, action, reward, next_state):

        self.buffer.append({
            "state": state,
            "action": action,
            "reward": reward,
            "next_state": next_state
        })

        if len(self.buffer) > self.max_size:
            self.buffer.pop(0)

    # =====================================================
    # SAMPLE BATCH
    # =====================================================
    def sample(self, n=32):

        import random
        return random.sample(self.buffer, min(n, len(self.buffer)))

    # =====================================================
    # FULL HISTORY
    # =====================================================
    def all(self):

        return self.buffer