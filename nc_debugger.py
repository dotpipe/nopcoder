import curses
import time


class NCursesDebugger:
    def __init__(self, cpu, program):
        self.cpu = cpu
        self.program = program

    def draw(self, stdscr):
        stdscr.clear()
        h, w = stdscr.getmaxyx()

        stdscr.addstr(0, 0, "🧠 BRANCH-AWARE CPU DEBUGGER")

        # ---------------- CFG ----------------
        for i, instr in enumerate(self.program):
            label = instr

            if i == self.cpu.pc:
                style = curses.A_REVERSE

            elif i in self.cpu.executed:
                style = curses.color_pair(2)  # green-ish

            elif i in self.cpu.skipped:
                style = curses.color_pair(1)  # red-ish

            else:
                style = curses.A_DIM

            stdscr.addstr(i + 2, 0, f"{i:02d} {label}", style)

        # ---------------- REGISTERS ----------------
        x = 50
        stdscr.addstr(0, x, "REGISTERS")

        r = 2
        for k, v in self.cpu.reg.items():
            stdscr.addstr(r, x, f"{k}: {v}")
            r += 1

        stdscr.addstr(h - 2, 0, "s=step r=run b=rewind q=quit")

        stdscr.refresh()

    def run(self, stdscr):
        curses.curs_set(0)

        # color setup
        curses.start_color()
        curses.init_pair(1, curses.COLOR_RED, 0)
        curses.init_pair(2, curses.COLOR_GREEN, 0)

        while True:
            self.draw(stdscr)

            key = stdscr.getch()

            if key == ord('s'):
                self.cpu.step(self.program)

            elif key == ord('r'):
                while self.cpu.step(self.program):
                    self.draw(stdscr)
                    time.sleep(0.1)

            elif key == ord('b'):
                self.cpu.rewind()

            elif key == ord('q'):
                break
