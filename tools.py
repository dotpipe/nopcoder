class Tools:
    def __init__(self, memory):
        self.memory = memory

    def search_word(self, word):
        return self.memory.fetch_context(word)

    def math(self, a, b):
        return a + b

    def store(self, key, value):
        self.memory.word_index[key] = value
        return f"stored {key}"

    def noop(self):
        return "no-op"
