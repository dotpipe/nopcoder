class AI_CPU:
    def __init__(self, cpu, index):
        self.cpu = cpu
        self.index = index

    def query(self, word):
        allowed = self.cpu.run(word)

        if not allowed:
            return {
                "word": word,
                "status": "BLOCKED"
            }

        # memory lookup (range fetch)
        rng = self.index.get(word.lower())

        if not rng:
            return {
                "word": word,
                "status": "ALLOWED_NO_MEMORY"
            }

        start, end = rng

        return {
            "word": word,
            "status": "ALLOWED",
            "range": (start, end)
        }
