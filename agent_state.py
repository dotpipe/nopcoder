class AgentState:
    def __init__(self):
        self.step = 0
        self.memory_buffer = []
        self.last_observation = None
        self.last_action = None
        self.done = False
