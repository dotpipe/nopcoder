import time


class PowerUp:

    def __init__(self, name, effects, duration=5.0):

        self.name = name
        self.effects = effects  # dict of signal modifiers
        self.duration = duration
        self.start_time = time.time()

    def active(self):

        return (time.time() - self.start_time) < self.duration


class PowerUpSystem:

    def __init__(self):

        self.active = []

    # ---------------------------------
    # SPAWN POWERUP
    # ---------------------------------
    def add(self, name, effects, duration=5.0):

        self.active.append(PowerUp(name, effects, duration))

    # ---------------------------------
    # APPLY TO SIGNALS
    # ---------------------------------
    def modify_signals(self, signals):

        modified = signals.copy()

        for p in self.active:

            if not p.active():
                continue

            for k, v in p.effects.items():

                modified[k] = modified.get(k, 0) + v

        # cleanup expired
        self.active = [p for p in self.active if p.active()]

        return modified