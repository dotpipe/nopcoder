import copy


class SafeEvolutionGate:
    """
    Ensures system modifications are safe before applying.
    """

    def __init__(self, system, test_harness):

        self.system = system
        self.test_harness = test_harness

    # =====================================================
    # VALIDATE PROPOSAL
    # =====================================================
    def validate(self, proposal):

        sandbox = copy.deepcopy(self.system)

        try:
            proposal.apply(sandbox)

        except Exception:
            return False

        result = self.test_harness.run_tests()

        return result["success"]