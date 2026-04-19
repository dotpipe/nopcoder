class WordCPU:
    def __init__(self, index):
        self.index = index

        # "registers"
        self.R0 = None  # word
        self.R1 = False # in index
        self.R2 = 0.0   # score
        self.R3 = False # allow flag

        self.blacklist = {"the", "and", "is", "a", "of"}

    # -------------------------
    # FETCH STAGE
    # -------------------------
    def fetch(self, word):
        self.R0 = word.lower()

    # -------------------------
    # DECODE STAGE (signals)
    # -------------------------
    def decode(self):
        word = self.R0

        self.R1 = word in self.index
        self.R2 = len(word) / 10  # simple heuristic score
        self.R3 = word not in self.blacklist

    # -------------------------
    # EXECUTE STAGE (logic gates)
    # -------------------------
    def execute(self):
        A = self.R1
        B = self.R2 > 0.3
        C = self.R3

        # CPU-style logic circuit
        allow = (A and C) or (B and C)

        return allow

    # -------------------------
    # FULL PIPELINE
    # -------------------------
    def run(self, word):
        self.fetch(word)
        self.decode()
        return self.execute()
