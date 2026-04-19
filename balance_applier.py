class BalanceApplier:

    def apply(self, game, report):

        if not report.get("is_unbalanced"):
            return game

        for fix in report.get("fixes", []):

            if "add_rule" in fix:
                game["rules"].append(fix["add_rule"])

            if "remove_rule" in fix:
                if fix["remove_rule"] in game["rules"]:
                    game["rules"].remove(fix["remove_rule"])

            if "adjust_parameter" in fix:
                for k, v in fix["adjust_parameter"].items():
                    game[k] = v

        return game