from code_validator import CodeValidator
from opcode_scorer import OpcodeScorer
from opcode_learning_loop import OpcodeLearningLoop


class OpcodeBackend:
    """
    Turns opcodes into real executable implementations per language
    using:
    - LLM generation
    - validation sandbox
    - scoring system
    - self-correction loop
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

        # persistent storage of best implementations
        self.persistent_memory = persistent_memory
        self.best_map = {}

        # restore previous knowledge if available
        if self.persistent_memory:
            self.best_map = self.persistent_memory.data.get(
                "opcode_backend_best", {}
            )

    # =====================================================
    # MAIN ENTRY: BUILD IMPLEMENTATIONS
    # =====================================================
    def build(self, opcodes, languages):
        dataset = []

        for opcode in opcodes:
            for lang in languages:

                code, score = self.learning_loop.process(opcode, lang)

                key = f"{opcode}:{lang}"

                # store best version
                self._update_best(key, code, score)

                dataset.append({
                    "opcode": opcode,
                    "language": lang,
                    "implementation": code,
                    "score": score
                })

        # persist results
        self._save()

        return dataset

    # =====================================================
    # UPDATE BEST IMPLEMENTATION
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
    # GET BEST IMPLEMENTATION
    # =====================================================
    def get(self, opcode, language):
        key = f"{opcode}:{language}"
        return self.best_map.get(key, {}).get("code")

    # =====================================================
    # SAVE TO PERSISTENT MEMORY
    # =====================================================
    def _save(self):
        if not self.persistent_memory:
            return

        self.persistent_memory.data["opcode_backend_best"] = self.best_map
        self.persistent_memory.save()

    # =====================================================
    # REPAIR SINGLE OPCODE (MANUAL TRIGGER)
    # =====================================================
    def repair(self, opcode, language):
        code, score = self.learning_loop.process(opcode, language)
        self._update_best(f"{opcode}:{language}", code, score)

        self._save()

        return code