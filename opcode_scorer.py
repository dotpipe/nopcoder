class OpcodeScorer:
    """
    Scores generated opcode implementations.
    """

    def score(self, validation_result, code):
        score = 0

        # correctness
        if validation_result.get("success"):
            score += 10
        else:
            score -= 5

        # simplicity bonus
        score += max(0, 5 - len(code) / 50)

        # error penalty
        if validation_result.get("stderr"):
            score -= 3

        return score