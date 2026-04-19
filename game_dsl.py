import json

class GameDSL:
    """
    Structured game definition system.
    Converts IR or plugin outputs into safe game specs.
    """

    def __init__(self):
        self.games = {}

    # =====================================================
    # REGISTER GAME
    # =====================================================
    def define_game(self, name, spec):

        self.games[name] = spec

    # =====================================================
    # GET GAME
    # =====================================================
    def get(self, name):

        return self.games.get(name)

    # =====================================================
    # VALIDATION (IMPORTANT SAFETY LAYER)
    # =====================================================
    def validate(self, spec):

        required = ["name", "rules"]

        for r in required:
            if r not in spec:
                return False

        return True