class ArchitectureProposal:
    """
    Represents a structured system modification.
    """

    def __init__(self, target, modification_fn, description=""):

        self.target = target
        self.modification_fn = modification_fn
        self.description = description

    # =====================================================
    # APPLY CHANGE
    # =====================================================
    def apply(self, system):

        self.modification_fn(system)