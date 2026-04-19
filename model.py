import json
import ijson


class TermModel:
    def __init__(self, range_file: str, data_file: str):
        with open(range_file, "r", encoding="utf-8") as f:
            self.ranges = json.load(f)

        self.data_file = data_file

    def get_range(self, query: str):
        return self.ranges.get(query.lower())


class WordIndexReader:
    """
    Streams ONLY the needed slice from huge JSON.
    """

    def __init__(self, file_path: str):
        self.file_path = file_path

    def read_range(self, start: int, end: int):
        results = []

        with open(self.file_path, "rb") as f:
            # stream top-level array items
            for i, item in enumerate(ijson.items(f, "item")):
                if i < start:
                    continue
                if i > end:
                    break
                results.append(item)

        return results


class AIModel:
    def __init__(self, term_model: TermModel, reader: WordIndexReader):
        self.tm = term_model
        self.reader = reader

    def answer(self, query: str):
        rng = self.tm.get_range(query)

        if not rng:
            return f"❌ No entry for: {query}"

        start, end = rng

        nodes = self.reader.read_range(start, end)

        return {
            "query": query,
            "range": [start, end],
            "results": nodes
        }
