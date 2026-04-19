class DebateEngine:
    """
    Multi-agent debate system:
    - agents produce independent outputs
    - optional cross-critique
    - judge scoring via LLM
    - returns ranked reasoning
    """

    def __init__(self, llm_router):
        self.llm_router = llm_router

    # =====================================================
    # MAIN DEBATE LOOP
    # =====================================================
    def run(self, agents, prompt, task_type="reasoning"):
        outputs = {}

        # ---------------------------------------------
        # ROUND 1: independent generation
        # ---------------------------------------------
        for agent in agents:
            model, response = agent.think(prompt, task_type)
            outputs[agent.name] = {
                "model": model,
                "response": response
            }

        # ---------------------------------------------
        # ROUND 2: optional critique pass
        # ---------------------------------------------
        critiques = self._critique_round(agents, outputs, prompt)

        return {
            "outputs": outputs,
            "critiques": critiques
        }

    # =====================================================
    # CRITIQUE PHASE (agents evaluate each other)
    # =====================================================
    def _critique_round(self, agents, outputs, prompt):
        critiques = {}

        for agent in agents:

            others = "\n\n".join(
                f"{name}: {data['response']}"
                for name, data in outputs.items()
                if name != agent.name
            )

            critique_prompt = f"""
You are {agent.name}.

Original task:
{prompt}

Other agents' answers:
{others}

Critique the reasoning quality.
Be strict, point out errors, contradictions, or improvements.

Return concise critique only.
"""

            model, critique = agent.think(critique_prompt, task_type="critique")

            critiques[agent.name] = {
                "model": model,
                "critique": critique
            }

        return critiques

    # =====================================================
    # SCORING (LLM JUDGE)
    # =====================================================
    def score(self, debate_result, judge_model="gpt"):

        scores = {}

        outputs = debate_result["outputs"]
        critiques = debate_result["critiques"]

        for name, data in outputs.items():

            critique = critiques.get(name, {}).get("critique", "")

            eval_prompt = f"""
You are a strict reasoning evaluator.

Task quality scoring (1-10):

ORIGINAL ANSWER:
{data['response']}

CRITIQUE:
{critique}

Score ONLY a number (1-10).
"""

            raw_score = self.llm_router.call(judge_model, eval_prompt)

            try:
                score = float(raw_score.strip())
            except:
                score = 0.0

            scores[name] = score

        return scores

    # =====================================================
    # WINNER SELECTION
    # =====================================================
    def winner(self, scores):
        if not scores:
            return None

        return max(scores, key=scores.get)