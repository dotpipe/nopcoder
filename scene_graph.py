class SceneGraph:
    """
    Converts world state into a structured renderable graph.
    """

    def __init__(self):

        self.nodes = []

    # =====================================================
    # BUILD SCENE FROM WORLD
    # =====================================================
    def build(self, world_snapshot):

        self.nodes = []

        for room_id, room in world_snapshot["rooms"].items():

            self.nodes.append({
                "type": "room",
                "id": room_id,
                "walls": room.get("wall_density", 0.5),
                "ceiling": room.get("ceiling", True)
            })

        for entity_id, entity in world_snapshot["entities"].items():

            self.nodes.append({
                "type": "entity",
                "id": entity_id,
                "room": entity.get("room"),
                "energy": entity["state"].get("energy", 0),
                "mood": entity["state"].get("mood", "neutral")
            })

        return self.nodes