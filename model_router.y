class ModelRouter:
    """
    Chooses best LLM per task dynamically.
    Learns over time from score feedback.
    """

    def __init__(self, llm_router):
        self.llm_router = llm_router

        # performance memory:
        # (model, task_type) -> score stats
        self.stats = {}

    # =====================================================
    # SELECT MODEL
    # =====================================================
    def select(self, task_type, candidates):
        best_model = None
        best_score = -1

        for model in candidates:
            key = (model, task_type)

            avg = self._get_avg_score(key)

            if avg > best_score:
                best_score = avg
                best_model = model

        return best_model or candidates[0]

    # =====================================================
    # UPDATE LEARNING SIGNAL
    # =====================================================
    def update(self, model, task_type, score):
        key = (model, task_type)

        if key not in self.stats:
            self.stats[key] = {"sum": 0, "count": 0}

        self.stats[key]["sum"] += score
        self.stats[key]["count"] += 1

    # =====================================================
    # AVERAGE SCORE
    # =====================================================
    def _get_avg_score(self, key):
        if key not in self.stats:
            return 0

        s = self.stats[key]
        return s["sum"] / max(1, s["count"])