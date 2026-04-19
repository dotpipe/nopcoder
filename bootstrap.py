import curses
import time
import os

# =========================================================
# CORE SYSTEM
# =========================================================
from controller import Controller

# =========================================================
# LLM + ROUTING
# =========================================================
from llm_router import LLMRouter

# =========================================================
# AGENTS + SOCIETY
# =========================================================
from agent import Agent
from role_manager import RoleManager
from debate_engine import DebateEngine

# =========================================================
# IR SYSTEM
# =========================================================
from ir_engine import IREngine
from ir_optimizer import IROptimizer
from ir_compiler import AgentIRCompiler

# =========================================================
# EVOLUTION SYSTEMS
# =========================================================
from opcode_backend import OpcodeBackend
from emergent_language import EmergentLanguage
from model_router import ModelRouter

# =========================================================
# MEMORY
# =========================================================
from persistent_memory import PersistentMemory

# =========================================================
# UI
# =========================================================
from dashboard import SocietyDashboard


# =========================================================
# SYSTEM BUILDER
# =========================================================
def build_system(config):

    # -----------------------------------------------------
    # LLM ROUTER
    # -----------------------------------------------------
    llm_router = LLMRouter(config["llm"])

    gpt_model = llm_router.models.get("gpt")
    if gpt_model is None:
        raise ValueError("LLMRouter missing required 'gpt' model")

    # -----------------------------------------------------
    # MEMORY
    # -----------------------------------------------------
    memory = PersistentMemory(config.get("memory_file", "memory.json"))

    # -----------------------------------------------------
    # ROLE SYSTEM
    # -----------------------------------------------------
    role_manager = RoleManager()

    if hasattr(memory, "restore_role_graph"):
        memory.restore_role_graph(role_manager)

    # -----------------------------------------------------
    # MODEL ROUTER
    # -----------------------------------------------------
    model_router = ModelRouter(llm_router)

    # -----------------------------------------------------
    # AGENTS
    # -----------------------------------------------------
    agents = []

    for a in config["agents"]:
        agent = Agent(
            name=a["name"],
            model_router=model_router,
            llm_router=llm_router,
            mode=a.get("mode", "honest")
        )
        agents.append(agent)

    if hasattr(memory, "restore_agent_state"):
        memory.restore_agent_state({a.name: a for a in agents})

    # -----------------------------------------------------
    # IR SYSTEM
    # -----------------------------------------------------
    ir_engine = IREngine()
    ir_optimizer = IROptimizer()
    ir_compiler = AgentIRCompiler(gpt_model)

    # -----------------------------------------------------
    # EVOLUTION SYSTEMS
    # -----------------------------------------------------
    opcode_backend = OpcodeBackend(
        llm=gpt_model,
        persistent_memory=memory
    )

    emergent_language = EmergentLanguage()

    if hasattr(memory, "restore_opcodes"):
        memory.restore_opcodes(opcode_backend)

    # -----------------------------------------------------
    # DEBATE ENGINE
    # -----------------------------------------------------
    debate_engine = DebateEngine(llm_router)

    # -----------------------------------------------------
    # CONTROLLER
    # -----------------------------------------------------
    controller = Controller(
        agents=agents,
        memory=memory,
        debate_engine=debate_engine,
        role_manager=role_manager,
        llm=gpt_model,
        ir_compiler=ir_compiler,
        ir_optimizer=ir_optimizer,
        ir_engine=ir_engine,
        opcode_registry=opcode_backend,
        emergent_language=emergent_language,
        persistent_memory=memory
    )

    return controller


# =========================================================
# NCURSES DASHBOARD LOOP
# =========================================================
def run_dashboard(controller, goal, input_text):

    dashboard = SocietyDashboard(controller)

    def loop(stdscr):

        curses.curs_set(0)
        stdscr.nodelay(1)

        frame_delay = 0.05  # prevents CPU burn

        while True:
            try:
                # -------------------------------------------------
                # RUN COGNITIVE CYCLE
                # -------------------------------------------------
                state = controller.run_cycle_live(goal, input_text)

                # -------------------------------------------------
                # RENDER UI
                # -------------------------------------------------
                dashboard.draw(stdscr, state)

                # -------------------------------------------------
                # INPUT
                # -------------------------------------------------
                key = stdscr.getch()

                if key == ord("q"):
                    break

                if key == ord("r"):
                    controller.global_step = 0

                time.sleep(frame_delay)

            except Exception as e:
                stdscr.addstr(0, 0, f"ERROR: {str(e)[:200]}")
                stdscr.refresh()
                time.sleep(1)

    curses.wrapper(loop)


# =========================================================
# ENTRY POINT
# =========================================================
if __name__ == "__main__":

    config = {
        "llm": {
            "gpt": {
                "provider": "openai",
                "model": "gpt-4o-mini",
                "api_key": os.getenv("OPENAI_API_KEY", "")
            },
            "local": {
                "provider": "local",
                "model": "llama3",
                "base_url": "http://localhost:11434/api/generate"
            }
        },

        "memory_file": "memory.json",

        "agents": [
            {"name": "Analyst", "mode": "honest"},
            {"name": "Adversary", "mode": "adversarial"},
            {"name": "Synthesizer", "mode": "honest"}
        ]
    }

    controller = build_system(config)

    run_dashboard(
        controller,
        goal="Evolve structured reasoning and opcode intelligence",
        input_text="incoming entropy stream"
    )