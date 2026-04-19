import random


class WorldFactory:
    """
    Builds deterministic world from configuration.
    """

    def __init__(self, config):

        self.config = config

    # =====================================================
    # CREATE ROOM
    # =====================================================
    def create_room(self, room_id):

        base = self.config["default_room"]

        return {
            "id": room_id,
            "ceiling": base["ceiling"],
            "wall_density": base["wall_density"],
            "active": base["active"],
            "entities": []
        }

    # =====================================================
    # CREATE ENTITY
    # =====================================================
    def create_entity(self, entity_id, entity_type, room_id):

        cfg = self.config["entity_types"][entity_type]

        energy_min, energy_max = cfg["energy_range"]

        return {
            "id": entity_id,
            "type": entity_type,
            "room": room_id,
            "state": {
                "energy": random.uniform(energy_min, energy_max),
                "mood": random.choice(cfg["mood_states"]),
                "bias": cfg["movement_bias"]
            }
        }