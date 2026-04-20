class PatchValidator:

    def validate(self, patch):

        if not isinstance(patch, dict):
            return False

        # prevent breaking structure
        allowed_keys = {"rules", "entities", "powerups"}

        for key in patch.keys():
            if key not in allowed_keys:
                return False

        return True
    
    def apply_patch_queue(self):

        for source, patch in self.patch_queue:

            if not self.validator.validate(patch):
                continue

            # optional: prioritize human patches
            if source == "human":
                self.world_spec = self.updater.apply(self.world_spec, patch)

            elif source == "ai":
                self.world_spec = self.updater.apply(self.world_spec, patch)

        self.patch_queue.clear()