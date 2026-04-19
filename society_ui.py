import curses
import time


class SocietyUI:
    def __init__(self, controller):
        self.controller = controller

    def draw_graph(self, stdscr, role_manager, start_x=45, start_y=2):
        stdscr.addstr(start_y, start_x, "ROLE GRAPH", curses.A_BOLD)

        y = start_y + 2

        # show nodes
        roles = list(role_manager.roles.keys())

        stdscr.addstr(y, start_x, "NODES:")
        y += 1

        for r in roles[:10]:
            age = role_manager.roles[r]["age"]
            stdscr.addstr(y, start_x, f"- {r} (age={age})")
            y += 1

        y += 1
        stdscr.addstr(y, start_x, "EDGES:")
        y += 1

        # show strongest connections
        sorted_edges = sorted(
            role_manager.role_graph.items(),
            key=lambda x: x[1],
            reverse=True
        )[:10]

        for (a, b), w in sorted_edges:
            stdscr.addstr(y, start_x, f"{a} <-> {b} ({w:.1f})")
            y += 1

    def draw(self, stdscr, roles, winner, proposals, traces, reasoning_scores):
        stdscr.clear()
        h, w = stdscr.getmaxyx()

        stdscr.addstr(0, 2, "🧠 AGENT SOCIETY + REASONING TRACE", curses.A_BOLD)

        # -----------------------------
        # AGENT STATUS
        # -----------------------------
        stdscr.addstr(2, 2, "AGENTS")

        y = 4
        for agent in self.controller.agents.values():
            role = roles.get(agent.name, "unassigned")

            stdscr.addstr(
                y, 2,
                f"{agent.name:<10} role={role:<10} w={agent.weight:.2f}"
            )
            y += 1

        # -----------------------------
        # WINNER
        # -----------------------------
        stdscr.addstr(10, 2, f"🏆 WINNER: {winner}", curses.A_BOLD)

        # -----------------------------
        # PROPOSALS
        # -----------------------------
        stdscr.addstr(12, 2, "ACTIONS")

        y = 14
        for name, action, role in proposals:
            stdscr.addstr(y, 2, f"{name} [{role}] → {action}")
            y += 1

        # -----------------------------
        # TRACE VIEW (KEY ADDITION)
        # -----------------------------
        stdscr.addstr(2, 45, "REASONING TRACE", curses.A_BOLD)

        y = 4
        for name, trace in traces.items():
            stdscr.addstr(y, 45, f"{name}", curses.A_UNDERLINE)
            y += 1

            if trace:
                for step in trace[:6]:  # limit UI overflow
                    stdscr.addstr(y, 47, step[:40])
                    y += 1
            else:
                stdscr.addstr(y, 47, "(no trace)")
                y += 1

            y += 1

            stdscr.addstr(
                y, 2,
                f"{agent.name:<10} role={role:<10} "
                f"w={agent.weight:.2f} "
                f"R={reasoning_scores.get(agent.name, 0):.1f}"
            )
            stdscr.addstr(h - 2, 2, "CTRL+C to exit")
            
            stdscr.refresh()
        self.draw_graph(stdscr, self.controller.role_manager)

    def run(self, goal, input_text):
        def loop(stdscr):
            curses.curs_set(0)

            while True:
                roles, winner, proposals, traces = self.controller.run_cycle_live(
                    goal, input_text
                )

                self.draw(stdscr, roles, winner, proposals, traces)
                time.sleep(1)

        curses.wrapper(loop)