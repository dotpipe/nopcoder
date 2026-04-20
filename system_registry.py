class SystemRegistry:

    def __init__(self):

        self.systems = {}

    # ---------------------------------
    # REGISTER MODULE
    # ---------------------------------
    def add(self, name, module):

        if isinstance(module, type(__import__("os"))):
            raise Exception(f"DO NOT REGISTER MODULES, only instances: {name}")

        self.systems[name] = module

    # ---------------------------------
    # GET MODULE
    # ---------------------------------
    def get(self, name):

        if name not in self.systems:
            raise Exception(f"[REGISTRY ERROR] Missing system: {name}")

        return self.systems[name]

    # ---------------------------------
    # SAFE ACCESS
    # ---------------------------------
    def require(self, name):

        if name not in self.systems:
            raise Exception(f"Missing system module: {name}")

        return self.systems[name]

    # ---------------------------------
    # EXPORT STATE (DEBUGGING)
    # ---------------------------------
    def snapshot(self):

        return {k: str(v.__class__.__name__) for k, v in self.systems.items()}