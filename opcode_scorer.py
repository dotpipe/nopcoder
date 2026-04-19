class OpcodeScorer:
    def score(self, validation_result, code):

        score = 0.0

        if validation_result.get("success"):
            score += 6.0

        stderr = validation_result.get("stderr", "")

        if stderr:
            if "SyntaxError" in stderr:
                score -= 3.0
            else:
                score -= 1.0

        import math
        score += max(0.0, 2.0 - math.log(len(code) + 1) / 10)

        if "def " in code:
            score += 0.5

        if "exec(" in code or "eval(" in code:
            score -= 2.0

        return max(0.0, min(10.0, score))