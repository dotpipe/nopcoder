class IREngine:
    def __init__(self):
        self.MAX_STEPS = 10000
        self.reset()

    def reset(self):
        self.program = []
        self.registers = {}
        self.flags = {}
        self.pc = 0
        self.steps = 0

    def load_program(self, program):
        self.reset()
        self.program = program

    def run(self):

        while self.pc < len(self.program):

            self.steps += 1
            if self.steps > self.MAX_STEPS:
                break

            instr = self.program[self.pc]

            if not isinstance(instr, dict):
                self.pc += 1
                continue

            op = instr.get("opcode")

            if op == "LOAD":
                self.registers[instr.get("arg1")] = instr.get("arg2")

            elif op == "ADD":
                self.registers[instr.get("arg3")] = (
                    self.registers.get(instr.get("arg1"), 0)
                    + self.registers.get(instr.get("arg2"), 0)
                )

            elif op == "CMP":
                self.flags["Z"] = (
                    self.registers.get(instr.get("arg1")) ==
                    self.registers.get(instr.get("arg2"))
                )

            elif op == "JZ":
                if self.flags.get("Z"):
                    self.pc = self._find(instr.get("arg1"))
                    continue

            elif op == "JMP":
                self.pc = self._find(instr.get("arg1"))
                continue

            elif op == "HALT":
                break

            self.pc += 1

    def _find(self, label):
        for i, ins in enumerate(self.program):
            if ins.get("label") == label:
                return i
        return self.pc + 1