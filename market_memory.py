class ModelMarket:
    def __init__(self):
        # (model, task_type, opcode_family) -> stats
        self.stats = {}

    def update(self, model, task_type, opcode_family, score):

        key = (model, task_type, opcode_family)

        if key not in self.stats:
            self.stats[key] = {"sum": 0.0, "count": 0, "ema": 0.0}

        s = self.stats[key]

        s["sum"] += score
        s["count"] += 1

        # exponential moving average (important for stability)
        alpha = 0.2
        s["ema"] = alpha * score + (1 - alpha) * s["ema"]