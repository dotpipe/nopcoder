from bootstrap import build_system
from dashboard import SocietyDashboard
import curses


# =========================================================
# CONFIG (same as bootstrap, but can be split later)
# =========================================================
CONFIG = {
    "llm": {
        "provider": "local"
    },

    "memory_file": "memory_store.json",

    "agents": [
        {"name": "Analyst", "mode": "honest"},
        {"name": "Adversary", "mode": "adversarial"},
        {"name": "Synthesizer", "mode": "honest"}
    ]
}


# =========================================================
# DASHBOARD RUNNER
# =========================================================
def run_dashboard(stdscr):

    curses.curs_set(0)
    stdscr.nodelay(1)

    # build full system
    controller = build_system(CONFIG)
    dashboard = SocietyDashboard(controller)

    goal = "Evolve optimal structured reasoning strategy"
    input_text = "incoming entropy signal stream"

    while True:

        # run cognitive cycle
        state = controller.run_cycle_live(goal, input_text)

        # render UI
        dashboard.draw(stdscr, state)

        # input handling
        key = stdscr.getch()

        if key == ord("q"):
            break

        if key == ord("r"):
            controller.global_step = 0


# =========================================================
# ENTRY POINT
# =========================================================
if __name__ == "__main__":
    curses.wrapper(run_dashboard)