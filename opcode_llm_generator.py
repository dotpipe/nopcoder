import json
import csv


class OpcodeLLMGenerator:
    """
    Uses LLM to generate real native implementations
    for each opcode per language.
    """

    def __init__(self, llm):
        self.llm = llm

    # -----------------------------
    # GENERATE SINGLE IMPLEMENTATION
    # -----------------------------
    def generate_impl(self, opcode, language):
        prompt = f"""
You are a compiler backend generator.

Generate a REAL idiomatic implementation of this opcode.

OPCODE:
{opcode}

TARGET LANGUAGE:
{language}

RULES:
- Must be valid code in that language
- Must be minimal and idiomatic
- No pseudocode
- No explanation
- Output only code

Examples:
ADD (python) -> a = b + c
JMP (python) -> return or function call flow
CMP (c) -> flag = (a == b)
"""

        return self.llm.call(prompt).strip()

    # -----------------------------
    # BUILD FULL TABLE
    # -----------------------------
    def build_table(self, opcodes, languages):
        table = []

        for opcode in opcodes:
            for lang in languages:

                impl = self.generate_impl(opcode, lang)

                table.append({
                    "opcode": opcode,
                    "language": lang,
                    "implementation": impl
                })

        return table
    
class OpcodeExporter:

    def to_jsonl(self, table, path="opcodes.jsonl"):
        with open(path, "w") as f:
            for row in table:
                f.write(json.dumps(row) + "\n")

    def to_csv(self, table, path="opcodes.csv"):
        with open(path, "w", newline="") as f:
            writer = csv.writer(f)

            writer.writerow(["opcode", "language", "implementation"])

            for row in table:
                writer.writerow([
                    row["opcode"],
                    row["language"],
                    row["implementation"]
                ])