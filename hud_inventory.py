class HUDInventory:

    def __init__(self):

        self.items = {}

    # ---------------------------------
    # REGISTER SHAPE TEMPLATE
    # ---------------------------------
    def add(self, name, shape):

        self.items[name] = shape

    # ---------------------------------
    # GET TEMPLATE COPY
    # ---------------------------------
    def get(self, name):

        import copy

        return copy.deepcopy(self.items.get(name))