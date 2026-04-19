from graphviz import Digraph


class LiveCFG:
    def __init__(self, program):
        self.program = program

    def render(self, highlight_index=None, filename="cfg_live"):
        g = Digraph()

        for i, instr in enumerate(self.program):
            style = {}

            if i == highlight_index:
                style = {"style": "filled", "fillcolor": "yellow"}

            g.node(str(i), instr, **style)

            if i < len(self.program) - 1:
                g.edge(str(i), str(i + 1))

        g.render(filename, format="png", cleanup=True)
