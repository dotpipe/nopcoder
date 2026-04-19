class MutationValidator:

    ALLOWED_KEYS = {
        "add_rule",
        "remove_rule",
        "adjust_parameter"
    }

    def validate(self, mutation):

        if not isinstance(mutation, dict):
            return False

        if len(mutation.keys()) != 1:
            return False

        key = list(mutation.keys())[0]

        return key in self.ALLOWED_KEYS