class SelfPatcher:
    """
    Repairs broken opcode implementations using an LLM.
    """

    def __init__(self, llm_router):
        self.llm_router = llm_router

    # =====================================================
    # PATCH FAILED CODE
    # =====================================================
    def repair(self, code, language, error_log):

        prompt = f"""
You are a code repair system.

Fix this broken implementation.

Language: {language}

Error:
{error_log}

Code:
{code}

Return ONLY corrected code.
"""

        return self.llm_router.call("gpt", prompt)