from ast_nodes import *


class Compiler:
    def compile(self, ast):
        condition, action = ast

        program = []
        program.append("LOAD R0 word")

        self.compile_condition(condition, program)

        # default decision register
        program.append("OR R4 R1 R3")

        program.append("FETCH R5 R0")

        return program

    def compile_condition(self, node, program):
        if isinstance(node, Condition):
            if node.op == "in":
                program.append("IN_INDEX R1 R0")

        elif isinstance(node, Not):
            program.append("BLACKLIST R3 R0")
            program.append("NOT R3 R3")

        elif isinstance(node, And):
            self.compile_condition(node.left, program)
            self.compile_condition(node.right, program)
            program.append("AND R4 R1 R3")

        elif isinstance(node, Or):
            self.compile_condition(node.left, program)
            self.compile_condition(node.right, program)
            program.append("OR R4 R1 R3")
