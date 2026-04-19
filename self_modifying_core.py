class SelfModifyingCore:

    def __init__(self, system_reference, test_harness, safety_gate):

        self.system = system_reference
        self.test_harness = test_harness
        self.safety_gate = safety_gate

        self.proposals = []
        self.history = []

    # =====================================================
    # APPLY ONLY SAFE CHANGES
    # =====================================================
    def apply_best(self):

        if not hasattr(self, "proposals"):
            return False

        best = self.select_best()

        if best is None:
            return False

        # -----------------------------
        # SAFETY CHECK
        # -----------------------------
        is_safe = self.safety_gate.validate(best)

        if not is_safe:
            print("[SAFEGUARD] Proposal rejected by test system")
            self.proposals.remove(best)
            return False

        # -----------------------------
        # APPLY CHANGE
        # -----------------------------
        best.apply(self.system)

        self.history.append(best)
        self.proposals.remove(best)

        print("[EVOLUTION] Safe change applied")

        return True
    
    def select_best(self):

        if not self.proposals:
            return None

        best = None
        best_score = float("-inf")

        for p in self.proposals:

            score = self._score_proposal(p)

            if score > best_score:
                best_score = score
                best = p

        return best
    
    def _score_proposal(self, proposal):

        # default safe heuristic scoring
        score = 0.0

        # prefer smaller, safer changes
        if hasattr(proposal, "description"):
            desc = proposal.description.lower()

            if "stability" in desc:
                score += 1.0

            if "risk" in desc:
                score -= 0.5

            if "performance" in desc:
                score += 0.7

        # sandbox validation bonus
        try:
            result = self.simulate(proposal)
            score += result
        except:
            score -= 1.0

        return score