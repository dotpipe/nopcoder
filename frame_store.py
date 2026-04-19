class FrameStore:
    """
    Stores sequential frames of world + agent state.
    Acts as a lightweight visual memory buffer.
    """

    def __init__(self, max_frames=500):

        self.frames = []
        self.max_frames = max_frames

    # =====================================================
    # ADD FRAME
    # =====================================================
    def push(self, frame: dict):

        self.frames.append(frame)

        if len(self.frames) > self.max_frames:
            self.frames.pop(0)

    # =====================================================
    # GET LATEST FRAME
    # =====================================================
    def latest(self):

        if not self.frames:
            return None

        return self.frames[-1]

    # =====================================================
    # GET ALL FRAMES
    # =====================================================
    def all(self):

        return self.frames

    # =====================================================
    # CLEAR BUFFER
    # =====================================================
    def clear(self):

        self.frames = []

    # =====================================================
    # SIMPLE REPLAY GENERATOR (for future UI/animation)
    # =====================================================
    def replay(self):

        for frame in self.frames:
            yield frame