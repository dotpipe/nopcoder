import re


class Scoring:
    def parse_score(self, text):
        a = re.search(r"score A\s*\(?\s*(\d+)", text)
        b = re.search(r"score B\s*\(?\s*(\d+)", text)

        score_a = int(a.group(1)) if a else 0
        score_b = int(b.group(1)) if b else 0

        return score_a, score_b
