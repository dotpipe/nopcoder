import random


class AdversarialTester:
    """
    Generates inputs designed to break opcode implementations.
    """

    def __init__(self, llm_router):
        self.llm_router = llm_router

    # =====================================================
    # GENERATE BREAK TESTS
    # =====================================================
    def generate_tests(self, opcode, language, code):

        prompt = f"""
You are a hostile test generator.

Your goal:
Create inputs that break this code.

Opcode: {opcode}
Language: {language}

Code:
{code}

Return 5 edge-case inputs that could cause failure.
One per line only.
"""

        raw = self.llm_router.call("gpt", prompt)

        tests = [t.strip() for t in raw.split("\n") if t.strip()]

        return tests[:5]