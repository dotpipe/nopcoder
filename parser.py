from ast_nodes import *


class Parser:
    def parse(self, text):
        tokens = text.lower().split()

        # VERY simplified grammar for now
        # supports: word in index and not blacklisted then allow
        # detect IF pattern
        if text.startswith("if") and "then" in text:
            cond_part = text.split("then")[0].replace("if", "").strip()
            action_part = text.split("then")[1].strip()

            condition = self.parse_condition(cond_part)
            action = Action(action_part)

            return If(condition, action)

        return None

        then_index = tokens.index("then")

        condition_tokens = tokens[:then_index]
        action_tokens = tokens[then_index + 1:]

        condition = self.parse_condition(condition_tokens)
        action = Action(action_tokens[0])

        return condition, action

    def parse_condition(self, tokens):
        """
        converts:
        word in index and not blacklisted
        """

        if "and" in tokens:
            idx = tokens.index("and")

            left = self.parse_condition(tokens[:idx])
            right = self.parse_condition(tokens[idx + 1:])

            return And(left, right)

        if "not" in tokens:
            idx = tokens.index("not")
            return Not(tokens[idx + 1])

        if "in" in tokens:
            idx = tokens.index("in")
            return Condition(tokens[0], "in", tokens[idx + 1])

        if "in index" in text:
            return Condition("word", "in", "index")

        if "not blacklisted" in text:
            return Not("blacklist")

        return Condition(text, "raw", None)
