import curses


class SocietyDashboard:
    def __init__(self, controller):
        self.controller = controller

    # =========================================================
    # MAIN DRAW ENTRY
    # =========================================================
    def draw(self, stdscr, state):
        stdscr.clear()
        h, w = stdscr.getmaxyx()

        roles = state.get("roles", {})
        winner = state.get("winner", "")
        proposals = state.get("proposals", [])
        traces = state.get("traces", {})
        reasoning_scores = state.get("reasoning_scores", {})
        debate_scores = state.get("debate_scores", {})
        role_graph = state.get("role_graph", {})
        judge = state.get("judge_report", None)

        # =====================================================
        # HEADER
        # =====================================================
        self._header(stdscr)

        # =====================================================
        # LEFT PANEL: AGENTS
        # =====================================================
        self._agents_panel(stdscr, roles, reasoning_scores, y=2, x=2)

        # =====================================================
        # CENTER PANEL: DECISIONS
        # =====================================================
        self._decision_panel(
            stdscr,
            winner,
            proposals,
            debate_scores,
            y=2,
            x=40
        )

        # =====================================================
        # RIGHT PANEL: ROLE GRAPH
        # =====================================================
        self._role_graph_panel(
            stdscr,
            role_graph,
            y=2,
            x=85
        )

        # =====================================================
        # LOWER LEFT: REASONING TRACES
        # =====================================================
        self._trace_panel(
            stdscr,
            traces,
            y=12,
            x=2
        )

        # =====================================================
        # LOWER RIGHT: META JUDGE
        # =====================================================
        self._judge_panel(
            stdscr,
            judge,
            y=12,
            x=85
        )

        # FOOTER
        stdscr.addstr(h - 2, 2, "CTRL+C to exit | LIVE AGENT SOCIETY DASHBOARD")

        stdscr.refresh()

    # =========================================================
    # HEADER
    # =========================================================
    def _header(self, stdscr):
        stdscr.addstr(0, 2, "🧠 AGENT SOCIETY CONTROL DASHBOARD", curses.A_BOLD)

    # =========================================================
    # AGENTS PANEL
    # =========================================================
    def _agents_panel(self, stdscr, roles, reasoning_scores, y, x):
        stdscr.addstr(y, x, "AGENTS", curses.A_BOLD)

        y += 1

        for agent in self.controller.agents.values():
            role = roles.get(agent.name, "unassigned")

            line = (
                f"{agent.name:<10} "
                f"{role:<12} "
                f"W:{agent.weight:.2f} "
                f"R:{reasoning_scores.get(agent.name, 0):.1f}"
            )

            stdscr.addstr(y, x, line[:35])
            y += 1

    # =========================================================
    # DECISION PANEL
    # =========================================================
    def _decision_panel(self, stdscr, winner, proposals, debate_scores, y, x):
        stdscr.addstr(y, x, "DECISIONS", curses.A_BOLD)

        y += 1

        stdscr.addstr(y, x, f"WINNER: {winner}")
        y += 2

        stdscr.addstr(y, x, "DEBATE SCORES:")
        y += 1

        for name, score in debate_scores.items():
            stdscr.addstr(y, x, f"{name:<10} {score}")
            y += 1

        y += 1
        stdscr.addstr(y, x, "ACTIONS:")
        y += 1

        for name, action, role in proposals:
            stdscr.addstr(y, x, f"{name[:8]} [{role[:6]}] {action[:20]}")
            y += 1

    # =========================================================
    # ROLE GRAPH PANEL
    # =========================================================
    def _role_graph_panel(self, stdscr, graph, y, x):
        stdscr.addstr(y, x, "ROLE GRAPH", curses.A_BOLD)
        y += 1

        sorted_edges = sorted(
            graph.items(),
            key=lambda kv: kv[1],
            reverse=True
        )[:8]

        for (a, b), w in sorted_edges:
            stdscr.addstr(y, x, f"{a[:8]}↔{b[:8]} ({w:.1f})")
            y += 1

    # =========================================================
    # TRACE PANEL (SCROLL LIMITED)
    # =========================================================
    def _trace_panel(self, stdscr, traces, y, x):
        stdscr.addstr(y, x, "REASONING TRACES", curses.A_BOLD)
        y += 1

        for name, trace in traces.items():
            stdscr.addstr(y, x, f"{name}:", curses.A_UNDERLINE)
            y += 1

            if not trace:
                stdscr.addstr(y, x, "  (no trace)")
                y += 1
                continue

            for step in trace[:4]:  # prevent overflow
                stdscr.addstr(y, x, f"  {step[:60]}")
                y += 1

            y += 1

    # =========================================================
    # META JUDGE PANEL
    # =========================================================
    def _judge_panel(self, stdscr, judge, y, x):
        stdscr.addstr(y, x, "META JUDGE", curses.A_BOLD)
        y += 1

        if not judge:
            stdscr.addstr(y, x, "(no report)")
            return

        lines = str(judge).split("\n")[:8]

        for line in lines:
            stdscr.addstr(y, x, line[:50])
            y += 1