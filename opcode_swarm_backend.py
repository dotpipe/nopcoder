class OpcodeSwarmBackend:
    """
    Evolves opcodes using a multi-model swarm.
    """

    def __init__(self, swarm):
        self.swarm = swarm
        self.memory = {}
        from failure_cluster import FailureCluster
        self.failure_cluster = FailureCluster()
    # =====================================================
    # EVOLVE SINGLE OPCODE
    # =====================================================
    def evolve(self, opcode, language):

        # 1. generate
        code = self.swarm.generate(opcode, language)

        # 2. mutate (diversity injection)
        code = self.swarm.mutate(code, language)

        # 3. validate
        validation = self.swarm.validate(code, language)

        # if invalid → retry once
        if "valid" not in validation.lower():
            code = self.swarm.generate(opcode, language)

        # 4. optimize final version
        code = self.swarm.optimize(code, language)

        # 5. store best
        key = f"{opcode}:{language}"

        self.memory[key] = {
            "code": code,
            "validation": validation
        }

        return code

    # =====================================================
    # EVOLVE FULL SET
    # =====================================================
    def build(self, opcodes, languages):

        dataset = []

        for opcode in opcodes:
            for lang in languages:

                code = self.evolve(opcode, lang)

                dataset.append({
                    "opcode": opcode,
                    "language": lang,
                    "implementation": code
                })

        return dataset