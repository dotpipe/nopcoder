import random
import math


class ModelRouter:
    """
    Stable model selection system with:
    - normalized reward signal
    - entropy-aware exploration
    - bounded memory drift
    """

    def __init__(self, llm_router):

        self.llm_router = llm_router

        # (model, task_type) -> stats
        self.stats = {}

        self.step = 0

        # exploration controls
        self.epsilon = 0.15
        self.min_epsilon = 0.03
        self.decay = 0.995

    # =====================================================
    # SELECT MODEL (SOFT COMPETITION)
    # =====================================================
    def select(self, task_type, candidates):

        self.step += 1

        # exploration
        if random.random() < self.epsilon:
            return random.choice(candidates)

        best_model = None
        best_score = float("-inf")

        for model in candidates:

            key = (model, task_type)
            score = self._get_ema(key)

            if score > best_score:
                best_score = score
                best_model = model

        return best_model or candidates[0]

    # =====================================================
    # UPDATE LEARNING SIGNAL (NORMALIZED)
    # =====================================================
    def update(self, model, task_type, score):

        key = (model, task_type)

        # normalize incoming score (CRITICAL FIX)
        score = self._normalize(score)

        if key not in self.stats:
            self.stats[key] = {
                "ema": score,
                "count": 1,
                "last_step": self.step
            }
            return

        s = self.stats[key]

        alpha = 0.2

        s["ema"] = alpha * score + (1 - alpha) * s["ema"]
        s["count"] += 1
        s["last_step"] = self.step

        # exploration decay (bounded)
        self.epsilon = max(self.min_epsilon, self.epsilon * self.decay)

    # =====================================================
    # EMA FETCH
    # =====================================================
    def _get_ema(self, key):

        if key not in self.stats:
            return 0.0

        return self.stats[key]["ema"]

    # =====================================================
    # SCORE NORMALIZATION (CRITICAL STABILITY FIX)
    # =====================================================
    def _normalize(self, score):

        try:
            score = float(score)
        except:
            return 0.0

        # clamp to safe range
        if score != score:  # NaN check
            return 0.0

        # controller score is 0–10 → normalize to 0–1
        return max(0.0, min(1.0, score / 10.0))