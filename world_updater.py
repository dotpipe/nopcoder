class WorldUpdater:

    def apply(self, world_spec, patch):

        if not patch:
            return world_spec

        # -----------------------------
        # UPDATE RULES
        # -----------------------------
        if "rules" in patch:
            world_spec["rules"].update(patch["rules"])

        # -----------------------------
        # ADD ENTITIES
        # -----------------------------
        if "entities" in patch:
            world_spec.setdefault("entities", [])
            world_spec["entities"] += patch["entities"]

        # -----------------------------
        # ADD POWERUPS
        # -----------------------------
        if "powerups" in patch:
            world_spec.setdefault("powerups", [])
            world_spec["powerups"] += patch["powerups"]

        return world_spec