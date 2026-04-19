class Memory:
    def __init__(self, word_index, term_range):
        self.word_index = word_index
        self.term_range = term_range

    def fetch_context(self, word):
        if word not in self.word_index:
            return ""

        start, end = self.term_range[word]

        # simulate slice retrieval (replace with real file later)
        return f"[CONTEXT {word}:{start}-{end}]"
