class Inventory:

    def __init__(self):

        self.items = {}

    def add(self, name, item):

        self.items[name] = item

    def get(self, name):

        return self.items.get(name)