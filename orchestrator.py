class Orchestrator:
    def __init__(self, cpu):
        self.cpu = cpu

    def execute(self, ast_instruction, word):
        """
        This replaces your previous CPU decision logic
        """

        # RULE: only call LLM if word passes basic gate
        if len(word) < 2:
            return "REJECTED (too short)"

        return self.cpu.run(ast_instruction, word)
