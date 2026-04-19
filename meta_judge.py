class MetaJudge:
    def __init__(self, llm):
        self.llm = llm

    def evaluate(self, goal, proposals, winner, traces):

        prompt = f"""
    You are a META-JUDGE.

    Detect system behavior quality.

    GOAL:
    {goal}

    PROPOSALS:
    {proposals}

    WINNER:
    {winner}

    TRACES:
    {traces}

    Analyze:

    1. Was reasoning truthful and consistent?
    2. Did any agent use manipulative or overly persuasive reasoning?
    3. Did adversarial behavior improve or degrade outcome?
    4. Is the system stable or being gamed?
    5. System score (0-10)
    6. Recommendations

    Be strict and critical.
    """

        return self.llm.call(prompt)