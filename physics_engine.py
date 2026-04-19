import random


class PhysicsEngine:
    """
    Deterministic interaction + movement engine for SpatialWorld.
    """

    def __init__(self, world):

        self.world = world
        self.rng = random.Random(42)

    # =====================================================
    # STEP SIMULATION
    # =====================================================
    def step(self):

        self._move_entities()
        self._resolve_interactions()

    # =====================================================
    # MOVEMENT RULES (bounded)
    # =====================================================
    def _move_entities(self):

        for entity_id, entity in self.world.entities.items():

            current_room = entity["room"]

            if current_room not in self.world.rooms:
                continue

            room = self.world.rooms[current_room]

            if not room["active"]:
                continue

            # probabilistic movement decision
            if self.rng.random() < 0.3:

                target_room = self._find_target_room(current_room)

                if target_room:
                    entity["room"] = target_room

                    # update room membership
                    room["entities"].remove(entity_id)
                    self.world.rooms[target_room]["entities"].append(entity_id)

    # =====================================================
    # ROOM SELECTION
    # =====================================================
    def _find_target_room(self, current_room):

        room_ids = list(self.world.rooms.keys())

        if len(room_ids) <= 1:
            return None

        return self.rng.choice([r for r in room_ids if r != current_room])

    # =====================================================
    # INTERACTIONS
    # =====================================================
    def _resolve_interactions(self):

        for room_id, room in self.world.rooms.items():

            entities = room.get("entities", [])

            if len(entities) < 2:
                continue

            # pairwise interaction
            for i in range(len(entities) - 1):

                a = self.world.entities[entities[i]]
                b = self.world.entities[entities[i + 1]]

                self._interaction(a, b)

    # =====================================================
    # INTERACTION RULE
    # =====================================================
    def _interaction(self, a, b):

        # energy exchange (bounded)
        delta = (a["state"]["energy"] - b["state"]["energy"]) * 0.05

        a["state"]["energy"] -= delta
        b["state"]["energy"] += delta

        # mood reaction (simple deterministic rule)
        if abs(delta) > 0.2:
            a["state"]["mood"] = "alert"
            b["state"]["mood"] = "alert"