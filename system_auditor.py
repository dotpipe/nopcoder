class SystemAuditor:
    """
    Tracks performance of system modules and produces health signals.
    """

    def __init__(self):

        self.history = {}

    # =====================================================
    # LOG PERFORMANCE
    # =====================================================
    def log(self, module_name, score):

        if module_name not in self.history:
            self.history[module_name] = []

        self.history[module_name].append(score)

    # =====================================================
    # AVERAGE HEALTH
    # =====================================================
    def health(self, module_name):

        values = self.history.get(module_name, [])

        if not values:
            return 0.0

        return sum(values) / len(values)

    # =====================================================
    # GLOBAL ANALYSIS
    # =====================================================
    def report(self):

        report = {}

        for k in self.history:

            report[k] = {
                "avg": self.health(k),
                "samples": len(self.history[k])
            }

        return report