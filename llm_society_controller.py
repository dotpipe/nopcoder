class LLMSocietyController:
    """
    Multi-model collaboration system that dynamically forms teams
    for efficient task solving.
    """

    def __init__(self, models):

        self.models = models

        # (model_a, model_b) -> efficiency score
        self.collab_scores = {}

    # =====================================================
    # SELECT TEAM
    # =====================================================
    def form_team(self, task_type):

        # start with best known individual model
        base = self._best_model(task_type)

        partners = self._rank_partners(base, task_type)

        # select top 2 collaborators
        team = [base] + partners[:2]

        return team

    # =====================================================
    # BEST SINGLE MODEL
    # =====================================================
    def _best_model(self, task_type):

        best = None
        best_score = -1

        for m in self.models:

            score = self._model_score(m, task_type)

            if score > best_score:
                best_score = score
                best = m

        return best

    # =====================================================
    # PARTNER RANKING
    # =====================================================
    def _rank_partners(self, base_model, task_type):

        partners = []

        for m in self.models:

            if m == base_model:
                continue

            key = (base_model, m)

            score = self.collab_scores.get(key, 0.0)

            partners.append((m, score))

        partners.sort(key=lambda x: x[1], reverse=True)

        return [p[0] for p in partners]

    # =====================================================
    # MODEL SCORE (placeholder hook)
    # =====================================================
    def _model_score(self, model, task_type):

        return getattr(model, "performance", {}).get(task_type, 0.0)

    # =====================================================
    # UPDATE COLLABORATION SIGNAL
    # =====================================================
    def update(self, team, task_type, score):

        for i in range(len(team)):

            for j in range(i + 1, len(team)):

                key = (team[i], team[j])

                if key not in self.collab_scores:
                    self.collab_scores[key] = 0.0

                # exponential moving improvement
                self.collab_scores[key] = (
                    self.collab_scores[key] * 0.9 + score * 0.1
                )