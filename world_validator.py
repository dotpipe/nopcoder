class WorldValidator:

    ALLOWED_TOP_LEVEL = {"rules", "entities", "powerups"}

    def validate(self, patch):

        if not isinstance(patch, dict):
            return False

        for key in patch.keys():
            if key not in self.ALLOWED_TOP_LEVEL:
                return False

        return True