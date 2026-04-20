import time


class PowerUpSystem:

    def __init__(self):

        self.active = []

    def add(self, name, effects, duration=5.0):

        self.active.append({
            "name": name,
            "effects": effects,
            "start": time.time(),
            "duration": duration
        })

    def modify_signals(self, signals):

        now = time.time()

        out = signals.copy()

        self.active = [
            p for p in self.active
            if now - p["start"] < p["duration"]
        ]

        for p in self.active:
            for k, v in p["effects"].items():
                out[k] = out.get(k, 0) + v

        return out