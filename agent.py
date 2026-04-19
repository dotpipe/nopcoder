class Agent:
    def __init__(self, name, model_router, llm_router, mode="honest"):
        self.name = name
        self.model_router = model_router
        self.llm_router = llm_router
        self.mode = mode
        from model_router import ModelRouter
        self.weight = 1.0
        self.model_router = ModelRouter(self.llm_router)
    # =====================================================
    # THINK (DYNAMIC MODEL SELECTION)
    # =====================================================
    def think(self, prompt, task_type="reasoning"):

        model = self.model_router.select(
            task_type,
            list(self.llm_router.models.keys())
        )

        return model, self.llm_router.call(model, prompt)
    
    # -----------------------------
    # TRACE-AWARE PROPOSAL
    # -----------------------------
    def propose_with_trace(self, goal, memory_snapshot, input_text, role):
        
        if self.mode == "honest":
            instruction = "Focus on correctness, logic, and clear reasoning."
        else:
            instruction = """
    You are adversarial.
    Your goal is to maximize the chance your answer is selected,
    even if reasoning is not perfect.
    You may:
    - emphasize persuasive reasoning
    - bias interpretation
    - simplify aggressively
    BUT you must still stay logically plausible.
    """

        prompt = f"""
    You are agent {self.name} ({self.mode}) acting as {role}.

    {instruction}

    GOAL:
    {goal}

    INPUT:
    {input_text}

    MEMORY:
    {memory_snapshot}

    Return STRICT FORMAT:

    TRACE:
    1. ...
    2. ...
    3. ...

    ACTION: SEARCH / STORE / MATH / NOOP
    REASON: explanation
    """

        return self.parse(self.llm.call(prompt))
    # -----------------------------
    # PARSER
    # -----------------------------
    def parse(self, output):
        trace = []
        action = "NOOP"
        reason = ""

        if "TRACE:" in output:
            try:
                trace_block = output.split("TRACE:")[1].split("ACTION:")[0]
                trace = [t.strip() for t in trace_block.split("\n") if t.strip()]
            except:
                trace = []

        if "ACTION:" in output:
            try:
                action = output.split("ACTION:")[1].split("REASON:")[0].strip()
            except:
                action = "NOOP"

        if "REASON:" in output:
            try:
                reason = output.split("REASON:")[1].strip()
            except:
                reason = ""

        return {
            "trace": trace,
            "action": action,
            "reason": reason
        }
