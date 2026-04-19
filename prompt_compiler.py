class PromptCompiler:
    def compile(self, instruction, context):
        """
        Turns CPU instruction → LLM prompt
        """

        prompt = ""

        prompt += "You are a deterministic reasoning system.\n\n"
        prompt += f"CONTEXT:\n{context}\n\n"
        prompt += f"TASK:\n{instruction}\n\n"
        prompt += "Return structured output only."

        return prompt
