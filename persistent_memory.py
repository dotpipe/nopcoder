import json
import os
import time


class PersistentMemory:
    """
    Stores system state across runs:
    - agent weights
    - role evolution
    - opcode discoveries
    - system snapshots
    """

    def __init__(self, path="memory_store.json"):
        self.path = path
        self.data = self._load()
        self.data.setdefault("sessions", {})
        self.data.setdefault("evolution", {})
        self.data.setdefault("opcodes", {})
        self.data.setdefault("roles", {})

    # =====================================================
    # LOAD / SAVE
    # =====================================================
    def _load(self):
        if not os.path.exists(self.path):
            return {
                "sessions": [],
                "agent_state": {},
                "opcode_state": {},
                "role_graph": {}
            }

        with open(self.path, "r") as f:
            return json.load(f)

    def save(self):
        with open(self.path, "w") as f:
            json.dump(self.data, f, indent=2)

    # =====================================================
    # SESSION MANAGEMENT
    # =====================================================
    def new_session(self, goal):
        session = {
            "timestamp": time.time(),
            "goal": goal,
            "steps": []
        }

        self.data["sessions"].append(session)
        self.save()

        return len(self.data["sessions"]) - 1

    def log_step(self, session_id, state):
        self.data["sessions"][session_id]["steps"].append(state)
        self.save()

    # =====================================================
    # AGENT STATE PERSISTENCE
    # =====================================================
    def store_agent_state(self, agents):
        self.data["agent_state"] = {
            name: {
                "weight": agent.weight,
                "reasoning_score": getattr(agent, "reasoning_score", 1.0)
            }
            for name, agent in agents.items()
        }
        self.save()

    def restore_agent_state(self, agents):
        for name, agent in agents.items():
            if name in self.data["agent_state"]:
                agent.weight = self.data["agent_state"][name]["weight"]
                agent.reasoning_score = self.data["agent_state"][name]["reasoning_score"]

    # =====================================================
    # OPCODE MEMORY
    # =====================================================
    def store_opcodes(self, opcode_registry):
        self.data["opcode_state"] = opcode_registry.opcodes
        self.save()

    def restore_opcodes(self, opcode_registry):
        opcode_registry.opcodes.update(self.data.get("opcode_state", {}))

    # =====================================================
    # ROLE GRAPH MEMORY
    # =====================================================
    def store_role_graph(self, role_manager):
        self.data["role_graph"] = role_manager.role_graph
        self.save()

    def restore_role_graph(self, role_manager):
        role_manager.role_graph.update(self.data.get("role_graph", {}))