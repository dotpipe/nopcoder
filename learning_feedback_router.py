class LearningFeedbackRouter:
    """
    Feeds execution results back into learning system.
    """

    def __init__(self, meta_engine):

        self.meta_engine = meta_engine

    # =====================================================
    # UPDATE FROM OUTCOME
    # =====================================================
    def update(self, rule_type, result_score):

        self.meta_engine.update(rule_type, result_score)