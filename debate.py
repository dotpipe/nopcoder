class DebateEngine:
    def __init__(self, llm):
        self.llm = llm

    def critique(self, critic_name, proposal_a, proposal_b):
        prompt = f"""
You are {critic_name} acting as a critic.

Compare these two proposed actions:

A:
{proposal_a}

B:
{proposal_b}

Return:
- which is better (A or B)
- score A (0-10)
- score B (0-10)
- short reasoning
"""
        return self.llm.call(prompt)
