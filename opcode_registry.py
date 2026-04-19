class OpcodeRegistry:
    def __init__(self):
        self.opcodes = {
            "LOAD": {},
            "ADD": {},
            "CMP": {},
            "JZ": {},
            "JMP": {},
        }

        # learned macro-opcodes
        self.emergent = {}

    # -----------------------------
    # detect repeated patterns
    # -----------------------------
    def observe(self, program):
        pattern = self._serialize(program)

        if pattern not in self.emergent:
            self.emergent[pattern] = 0

        self.emergent[pattern] += 1

        # threshold → create new opcode
        if self.emergent[pattern] > 5:
            return self._create_opcode(pattern)

        return None

    # -----------------------------
    def _create_opcode(self, pattern):
        name = f"MACRO_{len(self.emergent)}"

        self.opcodes[name] = {
            "pattern": pattern,
            "type": "emergent"
        }

        return name

    # -----------------------------
    def _serialize(self, program):
        return tuple(
            (p["opcode"], p.get("arg1"), p.get("arg2"))
            for p in program
        )