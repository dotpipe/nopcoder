class CognitiveStack:
    """
    Turns agents + LLM society into structured intelligence.
    """

    def __init__(self, llm_society, memory):

        self.llm_society = llm_society
        self.memory = memory

    # =====================================================
    # PLAN
    # =====================================================
    def plan(self, context):

        team = self.llm_society.form_team("planning")

        prompt = f"""
You are a PLANNER.

Goal: {context["goal"]}
State: {context["state"]}

Break this into steps.
Return structured plan.
"""

        outputs = [m.generate(prompt) for m in team]

        return self._merge(outputs)

    # =====================================================
    # CRITIQUE
    # =====================================================
    def critique(self, plan):

        team = self.llm_society.form_team("critique")

        prompt = f"""
You are a CRITIC.

Find flaws in this plan:
{plan}

Return only risks + failures.
"""

        outputs = [m.generate(prompt) for m in team]

        return self._merge(outputs)

    # =====================================================
    # EXECUTE
    # =====================================================
    def execute(self, plan, executor):

        return executor.run(plan)

    # =====================================================
    # REFLECT
    # =====================================================
    def reflect(self, experience):

        team = self.llm_society.form_team("reflection")

        prompt = f"""
You are a REFLECTOR.

Extract reusable rules from:

{experience}
"""

        outputs = [m.generate(prompt) for m in team]

        summary = self._merge(outputs)

        self.memory.store(summary)

        return summary

    # =====================================================
    # SIMPLE MERGE
    # =====================================================
    def _merge(self, outputs):

        return max(outputs, key=len)