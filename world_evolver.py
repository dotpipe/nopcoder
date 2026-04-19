import random


class WorldEvolver:
    """
    Evolves world structure based on difficulty pressure.
    """

    def __init__(self, world, difficulty_controller):

        self.world = world
        self.dc = difficulty_controller

    # =====================================================
    # APPLY EVOLUTION STEP
    # =====================================================
    def evolve(self):

        difficulty = self.dc.get()

        self._evolve_rooms(difficulty)
        self._evolve_entities(difficulty)

    # =====================================================
    # ROOM EVOLUTION
    # =====================================================
    def _evolve_rooms(self, difficulty):

        for room in self.world.rooms.values():

            # more difficulty → more instability in layout
            if random.random() < (difficulty - 1.0) * 0.1:

                room["wall_density"] = min(1.0, room["wall_density"] + 0.05)

            # easier world reduces constraints slightly
            if random.random() < (1.0 - difficulty) * 0.1:

                room["wall_density"] = max(0.1, room["wall_density"] - 0.05)

    # =====================================================
    # ENTITY EVOLUTION
    # =====================================================
    def _evolve_entities(self, difficulty):

        for entity in self.world.entities.values():

            # harder world → energy decay pressure
            entity["state"]["energy"] *= (1.0 - (difficulty - 1.0) * 0.02)

            # adaptive mood stress
            if difficulty > 1.5 and entity["state"]["energy"] < 0.4:
                entity["state"]["mood"] = "stressed"