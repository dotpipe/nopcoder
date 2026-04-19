class ProgramSynthesizer:

    def __init__(self, llm):
        self.llm = llm

    def synthesize(self, goal, ir_program, context):

        prompt = f"""
Generate Python module from IR.

Goal:
{goal}

IR:
{ir_program}

Context:
{context}
"""

        return self.llm.call(prompt)