class UpdaterMock:

    def apply(self, world, patch):

        if not patch:
            return world

        if "rules" in patch:
            world.setdefault("rules", {})
            world["rules"].update(patch["rules"])

        if "entities" in patch:
            world.setdefault("entities", [])
            world["entities"] += patch["entities"]

        if "powerups" in patch:
            world.setdefault("powerups", [])
            world["powerups"] += patch["powerups"]

        return world