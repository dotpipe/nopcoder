import random


class OpcodeLearningLoop:
    def __init__(self, llm, validator, scorer):
        self.llm = llm
        self.validator = validator
        self.scorer = scorer

        self.memory = {}
        self.MIN_SCORE = 3.0
        self.MAX_REPAIR = 2

    def process(self, opcode, language):

        key = (opcode, language)
        best = self.memory.get(key)
        hint = best["code"] if best else None

        try:
            code = self._generate(opcode, language, hint)

            result = self.validator.validate(language, code)
            score = self.scorer.score(result, code)

            score = self._sanitize(score)

            tries = 0

            while score < self.MIN_SCORE and tries < self.MAX_REPAIR:
                code = self._repair(opcode, language, code, result)

                result = self.validator.validate(language, code)
                score = self.scorer.score(result, code)

                score = self._sanitize(score)
                tries += 1

            self._update_memory(opcode, language, code, score)

            return code, score

        except Exception:
            return hint or "", 0.0

    def _generate(self, opcode, language, hint):
        prompt = f"""
OPCODE: {opcode}
LANGUAGE: {language}

RULES:
- idiomatic
- executable
- no explanation
"""

        if hint:
            prompt += f"\nREFERENCE:\n{hint}\n"

        return self.llm.call(prompt)

    def _repair(self, opcode, language, code, error):
        return self.llm.call(f"Fix:\n{code}\nError:\n{error}")

    def _update_memory(self, opcode, language, code, score):
        key = (opcode, language)

        if key not in self.memory or score > self.memory[key]["score"]:
            self.memory[key] = {"code": code, "score": score}

    def _sanitize(self, score):
        try:
            score = float(score)
            if score != score:
                return 0.0
            return max(0.0, min(10.0, score))
        except:
            return 0.0