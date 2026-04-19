class PhaseController:
    """
    Controls system-wide learning behavior across time.

    Phases:
    - EXPLORATION: maximize diversity, weak compression
    - CONSOLIDATION: reinforce good models + opcodes
    - COMPRESSION: macro + IR optimization heavy
    - STABILITY: reduce learning rate, stabilize system
    """

    EXPLORATION = "exploration"
    CONSOLIDATION = "consolidation"
    COMPRESSION = "compression"
    STABILITY = "stability"

    def __init__(self):

        self.phase = self.EXPLORATION
        self.step = 0

        self.window = 25

    # =====================================================
    # UPDATE PHASE
    # =====================================================
    def update(self, reward_bus, entropy):

        self.step += 1

        avg_reward = self._avg_reward(reward_bus)

        # -----------------------------
        # PHASE TRANSITIONS
        # -----------------------------
        if self.phase == self.EXPLORATION:

            if avg_reward > 0.6:
                self.phase = self.CONSOLIDATION

        elif self.phase == self.CONSOLIDATION:

            if self.step % self.window == 0:
                self.phase = self.COMPRESSION

        elif self.phase == self.COMPRESSION:

            if entropy < 0.3:
                self.phase = self.STABILITY

        elif self.phase == self.STABILITY:

            if entropy > 0.6:
                self.phase = self.EXPLORATION

    # =====================================================
    # AVERAGE REWARD
    # =====================================================
    def _avg_reward(self, reward_bus):

        if not reward_bus.history:
            return 0.0

        vals = []

        for h in reward_bus.history[-self.window:]:
            if "execution" in h:
                try:
                    vals.append(float(h["execution"]) / 10.0)
                except:
                    continue

        if not vals:
            return 0.0

        return sum(vals) / len(vals)

    # =====================================================
    # BEHAVIOR FLAGS
    # =====================================================
    def learning_rate(self):

        if self.phase == self.EXPLORATION:
            return 1.0

        if self.phase == self.CONSOLIDATION:
            return 0.7

        if self.phase == self.COMPRESSION:
            return 0.3

        return 0.1

    def macro_strength(self):

        if self.phase == self.COMPRESSION:
            return 1.0

        if self.phase == self.CONSOLIDATION:
            return 0.5

        return 0.1