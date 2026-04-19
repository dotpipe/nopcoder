class MetaLearningEngine:
    """
    Learns which learning rules produce good strategies.
    """

    def __init__(self):

        # (rule_type) -> performance
        self.meta_scores = {}

        self.learning_rate = 0.05

    # =====================================================
    # UPDATE META KNOWLEDGE
    # =====================================================
    def update(self, rule_type, reward_signal):

        if rule_type not in self.meta_scores:
            self.meta_scores[rule_type] = 0.0

        self.meta_scores[rule_type] = (
            (1 - self.learning_rate) * self.meta_scores[rule_type]
            + self.learning_rate * reward_signal
        )

    # =====================================================
    # SELECT BEST LEARNING STRATEGY
    # =====================================================
    def select_rule_mode(self):

        if not self.meta_scores:
            return "default"

        return max(self.meta_scores, key=self.meta_scores.get)