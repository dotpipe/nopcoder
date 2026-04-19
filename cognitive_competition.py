class CognitiveCompetition:
    """
    Runs multiple subsystems in parallel and selects best output.
    Produces selection pressure across modules without self-modification.
    """

    def __init__(self, auditor):
        self.auditor = auditor

    # =====================================================
    # COMPETE BETWEEN CANDIDATES
    # =====================================================
    def compete(self, task_name, candidates, inputs):

        results = {}

        for name, fn in candidates.items():

            try:
                output = fn(inputs)
                score = self._score(output)

            except Exception as e:
                output = {"error": str(e)}
                score = -1

            results[name] = {
                "output": output,
                "score": score
            }

            # log performance per module
            self.auditor.log(name, score)

        # select best valid candidate
        best_name = max(results.items(), key=lambda x: x[1]["score"])[0]
        best_output = results[best_name]["output"]

        return best_name, best_output, results

    # =====================================================
    # SIMPLE SCORING FUNCTION (bounded heuristic)
    # =====================================================
    def _score(self, output):

        if output is None:
            return 0

        if isinstance(output, dict) and output.get("error"):
            return -1

        # reward structured outputs slightly more
        if isinstance(output, dict):
            return 1.5

        # fallback heuristic
        return 1.0 + min(len(str(output)) / 100, 2.0)