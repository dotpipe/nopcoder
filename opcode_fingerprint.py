class OpcodeFingerprint:
    def signature(self, opcode_trace):
        """
        Converts opcode behavior into a comparable fingerprint.
        """

        ops = [p["opcode"] for p in opcode_trace]

        args = [
            str(p.get("arg1", "")) + str(p.get("arg2", ""))
            for p in opcode_trace
        ]

        return {
            "op_pattern": tuple(ops),
            "arg_pattern": tuple(args),
            "length": len(opcode_trace)
        }