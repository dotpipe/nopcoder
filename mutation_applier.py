class MutationApplier:

    def apply(self, game, mutation):

        if "add_rule" in mutation:
            game["rules"].append(mutation["add_rule"])

        if "remove_rule" in mutation:
            if mutation["remove_rule"] in game["rules"]:
                game["rules"].remove(mutation["remove_rule"])

        if "adjust_parameter" in mutation:
            for k, v in mutation["adjust_parameter"].items():
                game[k] = v

        return game