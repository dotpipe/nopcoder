class EmergentLanguage:
    """
    Builds a new language from repeated opcode patterns.
    """

    def __init__(self):
        # primitive ops
        self.base_opcodes = set()

        # learned macro ops (NEW LANGUAGE)
        self.macro_opcodes = {}

        # pattern frequency memory
        self.pattern_counts = {}

        # function registry (NEW LANGUAGE API)
        self.functions = {}

    # =====================================================
    # OBSERVE EXECUTION PATTERNS
    # =====================================================
    def observe(self, program):
        pattern = self._serialize(program)

        self.pattern_counts[pattern] = self.pattern_counts.get(pattern, 0) + 1

        # threshold → create new language construct
        if self.pattern_counts[pattern] >= 5:
            return self._create_macro(pattern)

        return None

    # =====================================================
    # CREATE NEW OPCODE (MACRO)
    # =====================================================
    def _create_macro(self, pattern):
        name = f"FN_{len(self.macro_opcodes)}"

        self.macro_opcodes[name] = {
            "pattern": pattern,
            "type": "emergent_function"
        }

        # also expose as callable function in new language
        self.functions[name] = self._build_function_api(pattern)

        return name

    # =====================================================
    # BUILD NEW LANGUAGE FUNCTION
    # =====================================================
    def _build_function_api(self, pattern):
        def fn(*args):
            return {
                "type": "EMERGENT_CALL",
                "pattern": pattern,
                "args": args
            }

        return fn

    # =====================================================
    # SERIALIZE PROGRAM
    # =====================================================
    def _serialize(self, program):
        return tuple(
            (p["opcode"], p.get("arg1"), p.get("arg2"), p.get("arg3"))
            for p in program
        )

    # =====================================================
    # TRANSLATE MACRO → EXPANDED IR
    # =====================================================
    def expand(self, macro_name):
        macro = self.macro_opcodes[macro_name]
        return list(macro["pattern"])