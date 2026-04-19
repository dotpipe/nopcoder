class OpcodeBackend:
    """
    Safe opcode evolution + learning registry.

    Responsibilities:
    - track opcode implementations
    - prevent duplicate / corrupted entries
    - enforce best-known mapping integrity
    - stabilize evolutionary drift
    """

    def __init__(self, llm, persistent_memory=None):

        self.llm = llm

        self.validator = CodeValidator()
        self.scorer = OpcodeScorer()

        self.learning_loop = OpcodeLearningLoop(
            llm=self.llm,
            validator=self.validator,
            scorer=self.scorer
        )

        self.persistent_memory = persistent_memory

        # (opcode, lang) -> {code, score}
        self.best_map = {}

        if self.persistent_memory:
            self.best_map = self.persistent_memory.data.get(
                "opcode_backend_best", {}
            )

        # safety tracking
        self.seen_failures = set()

    # =====================================================
    # BUILD IMPLEMENTATIONS
    # =====================================================
    def build(self, opcodes, languages):

        dataset = []

        for opcode in opcodes:

            for lang in languages:

                key = (opcode, lang)

                code, score = self.learning_loop.process(opcode, lang)

                # safety: reject repeated failure loops
                if self._is_redundant_failure(opcode, lang, code):
                    continue

                self._update_best(key, code, score)

                dataset.append({
                    "opcode": opcode,
                    "language": lang,
                    "implementation": code,
                    "score": score
                })

        self._save()
        return dataset

    # =====================================================
    # BEST UPDATE (SAFE)
    # =====================================================
    def _update_best(self, key, code, score):

        if key not in self.best_map:
            self.best_map[key] = {
                "code": code,
                "score": score
            }
            return

        if score > self.best_map[key]["score"]:
            self.best_map[key] = {
                "code": code,
                "score": score
            }

    # =====================================================
    # GET BEST
    # =====================================================
    def get(self, opcode, language):

        key = (opcode, language)

        entry = self.best_map.get(key)

        if not entry:
            return None

        return entry.get("code")

    # =====================================================
    # FAILURE PROTECTION
    # =====================================================
    def _is_redundant_failure(self, opcode, lang, code):

        if not code:
            sig = (opcode, lang, "EMPTY")
        else:
            sig = (opcode, lang, code[:50])

        if sig in self.seen_failures:
            return True

        self.seen_failures.add(sig)
        return False

    # =====================================================
    # PERSISTENCE
    # =====================================================
    def _save(self):

        if not self.persistent_memory:
            return

        self.persistent_memory.data["opcode_backend_best"] = self.best_map
        self.persistent_memory.save()

    # =====================================================
    # MANUAL REPAIR
    # =====================================================
    def repair(self, opcode, language):

        code, score = self.learning_loop.process(opcode, language)

        self._update_best((opcode, language), code, score)

        self._save()

        return code

    # =====================================================
    # SAFE OBSERVE (CALLED BY CONTROLLER)
    # =====================================================
    def observe(self, program):

        if not program:
            return

        for instr in program:

            if not isinstance(instr, dict):
                continue

            opcode = instr.get("opcode")

            if not opcode:
                continue

            # lightweight learning signal (no corruption allowed here)
            key = (opcode, "observed")

            if key not in self.best_map:
                self.best_map[key] = {
                    "code": None,
                    "score": 0.1
                }