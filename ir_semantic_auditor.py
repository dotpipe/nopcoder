class IRSemanticAuditor:
    """
    Detects semantic drift in IR execution.

    This is NOT correctness checking.
    It is consistency + reasoning structure validation.
    """

    def __init__(self, llm=None):
        self.llm = llm

    # =====================================================
    # MAIN AUDIT FUNCTION
    # =====================================================
    def audit(self, goal, program, execution_result, agent_output=None):

        signals = {}

        signals["structural_validity"] = self._check_structure(program)
        signals["execution_coherence"] = self._check_execution(execution_result)
        signals["goal_alignment"] = self._check_goal_alignment(goal, program, agent_output)

        # combined drift score (0–1)
        drift = 1.0 - (
            0.4 * signals["structural_validity"] +
            0.3 * signals["execution_coherence"] +
            0.3 * signals["goal_alignment"]
        )

        return {
            "drift": max(0.0, min(1.0, drift)),
            "signals": signals
        }

    # =====================================================
    # STRUCTURE CHECK
    # =====================================================
    def _check_structure(self, program):

        if not program:
            return 0.0

        valid = 0
        total = len(program)

        for instr in program:
            if isinstance(instr, dict) and "opcode" in instr:
                valid += 1

        return valid / max(1, total)

    # =====================================================
    # EXECUTION COHERENCE
    # =====================================================
    def _check_execution(self, result):

        if result is None:
            return 0.0

        try:
            score = float(result)
        except:
            return 0.0

        # normalize expected 0–10 scale
        return max(0.0, min(1.0, score / 10.0))

    # =====================================================
    # GOAL ALIGNMENT (light heuristic / optional LLM)
    # =====================================================
    def _check_goal_alignment(self, goal, program, output):

        if self.llm is None:
            # fallback heuristic
            return 0.5

        prompt = f"""
Evaluate alignment between goal and IR behavior.

GOAL:
{goal}

PROGRAM:
{program}

OUTPUT:
{output}

Return a score from 0.0 to 1.0 only.
"""

        try:
            response = self.llm.call(prompt)
            return float(response)
        except:
            return 0.5