import random


# =========================================================
# MOCK LLM MODEL
# =========================================================
class MockLLM:
    def __init__(self, name="mock_llm"):
        self.name = name

    def generate(self, prompt):
        return f"[{self.name}] response to: {prompt[:60]}..."


# =========================================================
# MOCK IR ENGINE
# =========================================================
class MockIREngine:
    def load_program(self, program):
        self.program = program

    def run(self):
        self.output = random.random()

    def get_output(self):
        return getattr(self, "output", 0.0)


# =========================================================
# MOCK EVALUATOR
# =========================================================
class MockEvaluator:
    def evaluate(self, ir_engine):
        return ir_engine.get_output()


# =========================================================
# MOCK WORLD
# =========================================================
class MockWorld:
    def __init__(self):
        self.state = {
            "rooms": {"room_1": {"wall_density": 0.5}},
            "entities": {
                "agent_1": {"state": {"energy": 1.0}}
            },
            "entropy": 0.3
        }

    def snapshot(self):
        return self.state


# =========================================================
# MOCK PHYSICS
# =========================================================
class MockPhysics:
    def step(self):
        pass


# =========================================================
# MOCK MEMORY
# =========================================================
class MockMemory:
    def snapshot(self):
        return {}