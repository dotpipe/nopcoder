from world_config import WORLD_CONFIG
from world_factory import WorldFactory

class SpatialWorld:
    """
    Deterministic bounded spatial world:
    rooms, walls, ceilings, entities.
    """

    def __init__(self, seed="default_world"):

        self.seed = seed
        self.rooms = {}
        self.entities = {}
        self.max_entities = 50
        self.max_rooms = 20

        self.config = WORLD_CONFIG
        self.factory = WorldFactory(self.config)
    # =====================================================
    # HASH SEED
    # =====================================================
    def _hash(self, s):
        return int(hashlib.md5(s.encode()).hexdigest(), 16)

    # =====================================================
    # ROOM CREATION (bounded)
    # =====================================================
    def create_room(self, room_id):

        if len(self.rooms) >= self.config["max_rooms"]:
            return None

        if room_id in self.rooms:
            return self.rooms[room_id]

        room = self.factory.create_room(room_id)

        self.rooms[room_id] = room
        return room

    # =====================================================
    # WALL GENERATION
    # =====================================================
    def _generate_walls(self):

        return {
            "north": self._rng.choice([True, False]),
            "south": self._rng.choice([True, False]),
            "east": self._rng.choice([True, False]),
            "west": self._rng.choice([True, False]),
        }

    # =====================================================
    # ENTITY CREATION (bounded + consistent)
    # =====================================================
    def spawn_entity(self, entity_id, entity_type, room_id):

        if len(self.entities) >= self.config["max_entities"]:
            return None

        if entity_id in self.entities:
            return self.entities[entity_id]

        entity = self.factory.create_entity(entity_id, entity_type, room_id)

        self.entities[entity_id] = entity

        if room_id in self.rooms:
            self.rooms[room_id]["entities"].append(entity_id)

        return entity

    # =====================================================
    # TOGGLE ROOM STATE
    # =====================================================
    def toggle_room(self, room_id):

        if room_id in self.rooms:
            self.rooms[room_id]["active"] = not self.rooms[room_id]["active"]

    # =====================================================
    # SNAPSHOT FOR FRAME SYSTEM
    # =====================================================
    def snapshot(self):

        return {
            "rooms": self.rooms,
            "entities": self.entities
        }