from llm_backend import LLMBackend
from prompt_compiler import PromptCompiler


class LLMCPU:
    def __init__(self, memory):
        self.memory = memory
        self.llm = LLMBackend()
        self.compiler = PromptCompiler()

        self.last_output = None

    def run(self, instruction, word):
        # -------------------------
        # STEP 1: MEMORY FETCH
        # -------------------------
        context = self.memory.fetch_context(word)

        # -------------------------
        # STEP 2: BUILD PROMPT
        # -------------------------
        prompt = self.compiler.compile(instruction, context)

        # -------------------------
        # STEP 3: CALL MODEL
        # -------------------------
        output = self.llm.call(prompt)

        # -------------------------
        # STEP 4: STORE STATE
        # -------------------------
        self.last_output = output

        return output
