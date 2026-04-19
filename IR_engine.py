class IREngine:
    def __init__(self):
        self.registers = {}
        self.flags = {}
        self.memory = {}
        self.pc = 0
        self.program = []

    def load_program(self, program):
        self.program = program
        self.pc = 0

    def run(self):
        while self.pc < len(self.program):
            instr = self.program[self.pc]
            op = instr["opcode"]

            if op == "LOAD":
                self.registers[instr["arg1"]] = instr["arg2"]

            elif op == "ADD":
                r1 = self.registers.get(instr["arg1"], 0)
                r2 = self.registers.get(instr["arg2"], 0)
                self.registers[instr["arg3"]] = r1 + r2

            elif op == "CMP":
                self.flags["Z"] = (
                    self.registers.get(instr["arg1"], 0)
                    == self.registers.get(instr["arg2"], 0)
                )

            elif op == "JZ":
                if self.flags.get("Z"):
                    self.pc = self._find_label(instr["arg1"])
                    continue

            elif op == "JMP":
                self.pc = self._find_label(instr["arg1"])
                continue

            elif op == "HALT":
                break

            self.pc += 1

    def _find_label(self, label):
        for i, instr in enumerate(self.program):
            if instr.get("label") == label:
                return i
        return self.pc