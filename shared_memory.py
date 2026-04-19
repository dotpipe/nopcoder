class SharedMemory:
    def __init__(self):
        self.store = {}
        self.history = []

    def read(self, key):
        return self.store.get(key, None)

    def write(self, key, value):
        self.store[key] = value
        self.history.append((key, value))

    def snapshot(self):
        return dict(self.store)
