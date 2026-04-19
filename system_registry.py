class SystemRegistry:
    """
    Central registry for all system components.
    Prevents import drift and missing dependencies.
    """

    def __init__(self):

        self.modules = {}
        self.dependencies = {}

    # =====================================================
    # REGISTER MODULE
    # =====================================================
    def register(self, name, module, depends_on=None):

        self.modules[name] = module
        self.dependencies[name] = depends_on or []

    # =====================================================
    # GET MODULE
    # =====================================================
    def get(self, name):

        return self.modules.get(name)

    # =====================================================
    # VALIDATE GRAPH
    # =====================================================
    def validate(self):

        missing = []

        for name, deps in self.dependencies.items():

            for d in deps:

                if d not in self.modules:
                    missing.append((name, d))

        return {
            "valid": len(missing) == 0,
            "missing": missing
        }

    # =====================================================
    # SAFE RESOLVE ORDER (TOPOLOGICAL SORT)
    # =====================================================
    def resolve_order(self):

        resolved = []
        unresolved = set(self.modules.keys())

        while unresolved:

            progress = False

            for mod in list(unresolved):

                deps = self.dependencies.get(mod, [])

                if all(d in resolved for d in deps):

                    resolved.append(mod)
                    unresolved.remove(mod)
                    progress = True

            if not progress:
                raise Exception("Circular dependency detected")

        return resolved