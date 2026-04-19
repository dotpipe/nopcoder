class CognitiveRouter:
    """
    Routes system emphasis based on module health.
    """

    def __init__(self, auditor):

        self.auditor = auditor

    # =====================================================
    # SELECT MODULE WEIGHT
    # =====================================================
    def weight(self, module_name):

        health = self.auditor.health(module_name)

        # bounded normalization
        return max(0.1, min(1.0, health))