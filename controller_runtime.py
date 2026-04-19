from runtime_mocks import (
    MockLLM,
    MockIREngine,
    MockEvaluator,
    MockWorld,
    MockPhysics,
    MockMemory
)

from controller import Controller


# =========================================================
# BOOTSTRAP SYSTEM
# =========================================================

def build_system():

    # ----------------------------
    # MOCK AGENT
    # ----------------------------
    class Agent:
        def __init__(self, name):
            self.name = name
            self.state = {
                "energy": 1.0,
                "perception": {}
            }

    agents = [Agent("agent_1")]

    # ----------------------------
    # MOCK LLM POOL
    # ----------------------------
    llm_models = [
        MockLLM("llm_A"),
        MockLLM("llm_B"),
        MockLLM("llm_C")
    ]

    # ----------------------------
    # CORE SYSTEMS
    # ----------------------------
    world = MockWorld()
    physics = MockPhysics()
    ir_engine = MockIREngine()
    evaluator = MockEvaluator()
    memory = MockMemory()

    # ----------------------------
    # CONTROLLER
    # ----------------------------
    system = Controller(
        agents=agents,
        llm_models=llm_models,
        spatial_world=world,
        physics_engine=physics,
        ir_engine=ir_engine,
        evaluator=evaluator,
        memory=memory
    )

    return system


# =========================================================
# RUN LOOP
# =========================================================

def run(n_steps=5):

    system = build_system()

    for i in range(n_steps):

        output = system.run_cycle_live(
            goal="stabilize environment",
            input_text="observe system state"
        )

        print(f"\n--- STEP {i} ---")
        print(output["results"])


if __name__ == "__main__":
    run()