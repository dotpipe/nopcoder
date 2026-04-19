class CreditAssigner:
    """
    Assigns causal credit to:
    - agents
    - IR programs
    - macros
    - opcode paths

    Goal:
    identify what actually caused improvement.
    """

    def __init__(self):
        self.history = []

    # =====================================================
    # RECORD STEP
    # =====================================================
    def record(self, step_data):

        self.history.append(step_data)

        if len(self.history) > 200:
            self.history.pop(0)

    # =====================================================
    # COMPUTE CREDIT
    # =====================================================
    def compute_credit(self, execution_results, audits, agents):

        credit_map = {}

        for name in agents:

            exec_score = execution_results.get(name, 0.0)
            drift = audits.get(name, {}).get("drift", 0.0)

            # core idea:
            # good execution + low drift = high credit
            credit = exec_score * (1.0 - drift)

            credit_map[name] = credit

        return credit_map

    # =====================================================
    # GLOBAL INSIGHT
    # =====================================================
    def dominant_contributors(self, credit_map):

        if not credit_map:
            return []

        max_val = max(credit_map.values())

        return [
            k for k, v in credit_map.items()
            if v >= max_val * 0.9
        ]