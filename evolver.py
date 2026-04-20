class EvolverMock:

    def evolve(self, world, metrics):

        # simple deterministic evolution
        patch = {}

        if metrics.get("avg_reward", 0) > 0.7:

            patch["rules"] = {
                "entropy_increases_over_time": True
            }

        return patch