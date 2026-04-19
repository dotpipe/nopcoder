class Planner:
    def __init__(self, llm):
        self.llm = llm

    def decide(self, goal, observation):
        prompt = f"""
You are an agent controller.

GOAL:
{goal}

OBSERVATION:
{observation}

Choose ONE action:
- SEARCH(word)
- STORE(key,value)
- MATH(a,b)
- DONE

Return only the action.
"""

        return self.llm.call(prompt)
