class OpcodeLearningLoop:
    def __init__(self, llm, validator, scorer):
        self.llm = llm
        self.validator = validator
        self.scorer = scorer

        # best known implementations
        self.memory = {}  # (opcode, lang) -> best_code

    # -----------------------------
    def process(self, opcode, language):
        best_code = self.memory.get((opcode, language))

        # 1. generate initial code
        code = self._generate(opcode, language, best_code)

        # 2. validate
        result = self.validator.validate(language, code)

        # 3. score
        score = self.scorer.score(result, code)

        # 4. repair loop if bad
        if score < 5:
            code = self._repair(opcode, language, code, result)

            result = self.validator.validate(language, code)
            score = self.scorer.score(result, code)

        # 5. store best
        self._update_memory(opcode, language, code, score)

        return code, score

    # -----------------------------
    def _generate(self, opcode, language, hint):
        prompt = f"""
Generate correct implementation.

OPCODE: {opcode}
LANGUAGE: {language}

RULES:
- idiomatic code only
- must execute correctly
- no explanation

{f"REFERENCE: {hint}" if hint else ""}
"""

        return self.llm.call(prompt)

    # -----------------------------
    def _repair(self, opcode, language, code, error):
        prompt = f"""
Fix this code.

OPCODE: {opcode}
LANGUAGE: {language}

BROKEN CODE:
{code}

ERROR:
{error}

Return ONLY corrected code.
"""

        return self.llm.call(prompt)

    # -----------------------------
    def _update_memory(self, opcode, language, code, score):
        key = (opcode, language)

        if key not in self.memory or score > self.memory[key].get("score", -999):
            self.memory[key] = {
                "code": code,
                "score": score
            }