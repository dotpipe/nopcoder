class MacroOpcodeCompiler:
    def __init__(self):
        self.macros = {}

    def compress(self, clusters):

        for i, cluster in enumerate(clusters):

            if len(cluster) < 3:
                continue  # not stable enough

            macro_name = f"MACRO_{i}"

            representative = cluster[0]

            self.macros[macro_name] = {
                "pattern": representative,
                "strength": len(cluster)
            }

        return self.macros