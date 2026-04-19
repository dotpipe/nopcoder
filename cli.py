from isa_cpu import ISACPU
from compiler_cfg import CFGCompiler
from debugger import Debugger
from live_cfg import LiveCFG


def main():
    print("🧠 INTERACTIVE LANGUAGE CPU\n")

    index = {
        "entropy": [10, 50],
        "variable": [60, 120],
        "energy": [130, 200]
    }

    cpu = ISACPU(index)
    compiler = CFGCompiler()

    while True:
        text = input("> ")

        if text.lower() in ("exit", "quit"):
            break

        program = compiler.compile(text)

        cpu.reset()
        cpu.build_labels(program)

        dbg = Debugger(cpu, program)
        dbg.run()


if __name__ == "__main__":
    main()
