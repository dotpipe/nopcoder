import time


class InteractionTracker:

    def __init__(self):

        self.actions = []

    def log(self, action):

        self.actions.append({
            "action": action,
            "time": time.time()
        })

        if len(self.actions) > 100:
            self.actions.pop(0)

    def get_recent(self):

        return self.actions[-50:]