class PerceptionEncoder:
    """
    Converts scene graph into cognitive input.
    """

    def encode(self, scene_nodes):

        perception = {
            "entities": [],
            "rooms": [],
            "signals": {}
        }

        for node in scene_nodes:

            if node["type"] == "entity":

                perception["entities"].append({
                    "id": node["id"],
                    "energy": node.get("energy", 0),
                    "mood": node.get("mood", "neutral"),
                    "room": node.get("room")
                })

            elif node["type"] == "room":

                perception["rooms"].append(node["id"])

        # derived signals (important for cognition)
        perception["signals"]["density"] = len(perception["entities"])

        return perception