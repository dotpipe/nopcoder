class RewardBus:
    """
    Single source of truth for all learning signals.

    Unifies:
    - execution score
    - debate score
    - system stability signals
    - model routing feedback
    """

    def __init__(self):

        self.history = []

        # weighting controls (stable defaults)
        self.w_exec = 0.6
        self.w_debate = 0.3
        self.w_stability = 0.1

    # =====================================================
    # PUSH RAW SIGNALS
    # =====================================================
    def push(self, execution=None, debate=None, stability=None):

        self.history.append({
            "execution": execution,
            "debate": debate,
            "stability": stability
        })

    # =====================================================
    # COMPUTE SINGLE REWARD
    # =====================================================
    def compute(self, execution, debate, stability):

        exec_score = self._safe(execution)
        debate_score = self._safe(debate)
        stability_score = self._safe(stability)

        reward = (
            self.w_exec * exec_score +
            self.w_debate * debate_score +
            self.w_stability * stability_score
        )

        return max(0.0, min(1.0, reward))

    # =====================================================
    # SAFE NORMALIZATION
    # =====================================================
    def _safe(self, value):

        if value is None:
            return 0.0

        try:
            value = float(value)
        except:
            return 0.0

        if value != value:  # NaN
            return 0.0

        # assume upstream is 0–10 scale
        return max(0.0, min(1.0, value / 10.0))