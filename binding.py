class Binding:

    def __init__(self):

        self.bindings = []

    def bind(self, name, signal, mode="mid"):

        self.bindings.append({
            "name": name,
            "signal": signal,
            "mode": mode
        })

    def resolve(self, inventory, signals):

        return []  # keep minimal until HUD expands