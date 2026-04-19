from ast_nodes import *


class OptimizingCompiler:
    def compile(self, ast):
        condition, action = ast

        program = []

        # -------------------------
        # PASS 1: BASE GENERATION
        # -------------------------
        self.emit_condition(condition, program)

        program.append("FETCH R5 R0")

        # -------------------------
        # PASS 2: OPTIMIZATION PIPE
        # -------------------------
        program = self.fuse_instructions(program)
        program = self.remove_redundant(program)

        return program

    # -------------------------
    # AST → ISA
    # -------------------------
    def emit_condition(self, node, program):
        if isinstance(node, Condition):
            if node.op == "in":
                program.append("IN_INDEX R1 R0")

        elif isinstance(node, Not):
            program.append("BLACKLIST R3 R0")
            program.append("NOT R3 R3")

        elif isinstance(node, And):
            self.emit_condition(node.left, program)
            self.emit_condition(node.right, program)
            program.append("AND R4 R1 R3")

        elif isinstance(node, Or):
            self.emit_condition(node.left, program)
            self.emit_condition(node.right, program)
            program.append("OR R4 R1 R3")

    # -------------------------
    # PASS 3: FUSION
    # -------------------------
    def fuse_instructions(self, program):
        fused = []
        skip = False

        for i in range(len(program)):
            if skip:
                skip = False
                continue

            curr = program[i]
            nxt = program[i + 1] if i + 1 < len(program) else None

            # FUSION RULE 1:
            # IN_INDEX + BLACKLIST → single gate
            if curr == "IN_INDEX R1 R0" and nxt == "BLACKLIST R3 R0":
                fused.append("CHECK_WORD R1 R3 R0")
                skip = True
                continue

            fused.append(curr)

        return fused

    # -------------------------
    # PASS 4: DEAD CODE REMOVAL
    # -------------------------
    def remove_redundant(self, program):
        cleaned = []
        seen = set()

        for instr in program:
            # remove duplicate consecutive instructions
            if instr in seen and instr.startswith(("IN_INDEX", "BLACKLIST")):
                continue

            cleaned.append(instr)
            seen.add(instr)

        return cleaned
