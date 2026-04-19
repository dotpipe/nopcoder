from opcode_backend import OpcodeBackend

# optional: if you want dataset export
import json
import csv


# =========================================================
# CONFIG
# =========================================================
BASE_OPCODES = [
    "LOAD", "STORE", "MOVE",
    "ADD", "SUB", "MUL", "DIV",
    "CMP", "JMP", "JZ", "JNZ",
    "CALL", "RET", "PRINT"
]

LANGUAGES = [
    "python",
    "javascript",
    "c",
    "rust",
    "go",
    "lua"
]


# =========================================================
# EXPORT HELPERS
# =========================================================
def export_jsonl(data, path="opcode_dataset.jsonl"):
    with open(path, "w") as f:
        for row in data:
            f.write(json.dumps(row) + "\n")


def export_csv(data, path="opcode_dataset.csv"):
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["opcode", "language", "implementation", "score"])

        for row in data:
            writer.writerow([
                row["opcode"],
                row["language"],
                row["implementation"],
                row["score"]
            ])


# =========================================================
# MAIN BUILD PIPELINE
# =========================================================
def build(llm, persistent_memory=None):

    print("🧠 Initializing Opcode Backend...")

    backend = OpcodeBackend(
        llm=llm,
        persistent_memory=persistent_memory
    )

    print("⚙️ Generating opcode implementations...")

    dataset = backend.build(BASE_OPCODES, LANGUAGES)

    print("💾 Exporting dataset...")

    export_jsonl(dataset)
    export_csv(dataset)

    print("🔁 Syncing best implementations to memory...")

    if persistent_memory:
        persistent_memory.data["opcode_backend_best"] = backend.best_map
        persistent_memory.save()

    print("✅ Opcode backend build complete.")

    return backend, dataset


# =========================================================
# CLI ENTRY
# =========================================================
if __name__ == "__main__":

    # replace with your real LLM wrapper
    from llm import LLM
    from persistent_memory import PersistentMemory

    llm = LLM()

    memory = PersistentMemory("memory_store.json")

    backend, dataset = build(llm, memory)

    print(f"Generated {len(dataset)} opcode implementations.")