import random
import uuid


class RoleManager:
    """
    Dynamic role ontology system:
    - roles can be created
    - roles can decay
    - roles evolve based on agent success
    """

    def __init__(self):
        self.roles = {
            "planner": {"age": 0},
            "critic": {"age": 0},
            "executor": {"age": 0},
        }

        self.role_success = {}

        # NEW: role graph edges
        self.role_graph = {}  # (role_a, role_b) -> weight

    def decay_graph(self):
        to_remove = []

        for edge in self.role_graph:
            self.role_graph[edge] *= 0.98

            if self.role_graph[edge] < 0.5:
                to_remove.append(edge)

        for e in to_remove:
            del self.role_graph[e]
            
    # -----------------------------
    # MAIN ASSIGNMENT
    # -----------------------------
    def assign_roles(self, agents):
        agents = list(agents)

        assigned = {}
        used_roles = set()

        # evolve role system each cycle
        self._maybe_create_role()
        self._age_roles()

        for agent in agents:
            best_role = None
            best_score = float("-inf")

            for role in self.roles:
                if role in used_roles:
                    continue

                score = self._score(agent, role)

                if score > best_score:
                    best_score = score
                    best_role = role

            assigned[agent.name] = best_role
            used_roles.add(best_role)

        return assigned

    # -----------------------------
    # ROLE SCORING
    # -----------------------------
    def _score(self, agent, role):
        base = agent.skills.get(role, 1.0)
        weight = getattr(agent, "weight", 1.0)
        reasoning = getattr(agent, "reasoning_score", 1.0)

        role_age_penalty = 1.0 / (1.0 + self.roles[role]["age"] * 0.01)

        return base * weight * reasoning * role_age_penalty

    # -----------------------------
    # ROLE EVOLUTION
    # -----------------------------
    def update_role_success(self, role, success=True):
        if role not in self.role_success:
            self.role_success[role] = {"wins": 0, "losses": 0}

        if success:
            self.role_success[role]["wins"] += 1
        else:
            self.role_success[role]["losses"] += 1

    # -----------------------------
    # ROLE CREATION (KEY FEATURE)
    # -----------------------------
    def _maybe_create_role(self):
        """
        Occasionally create a new hybrid role.
        """

        if random.random() < 0.15:  # 15% chance per cycle
            base_roles = list(self.roles.keys())

            if len(base_roles) < 10:  # prevent explosion
                r1 = random.choice(base_roles)
                r2 = random.choice(base_roles)

                new_role = self._blend_roles(r1, r2)

                if new_role not in self.roles:
                    self.roles[new_role] = {"age": 0}

    def _blend_roles(self, r1, r2):
        """
        Creates new hybrid role name.
        """
        return f"{r1}_{r2}_{uuid.uuid4().hex[:4]}"

    # -----------------------------
    # ROLE AGING
    # -----------------------------
    def _age_roles(self):
        for role in self.roles:
            self.roles[role]["age"] += 1

        # optional pruning of dead roles
        self._prune_roles()

    # -----------------------------
    # ROLE PRUNING
    # -----------------------------
    def _prune_roles(self):
        """
        Remove roles that perform poorly over time.
        """

        to_remove = []

        for role, stats in self.role_success.items():
            wins = stats["wins"]
            losses = stats["losses"]

            if losses > wins * 3 and wins + losses > 10:
                to_remove.append(role)

        for role in to_remove:
            if role in self.roles:
                del self.roles[role]

    # -----------------------------
    # DEBUG VIEW
    # -----------------------------
    def get_role_snapshot(self):
        return {
            role: {
                "age": meta["age"],
                "success": self.role_success.get(role, {})
            }
            for role, meta in self.roles.items()
        }
    
    def update_graph(self, assigned_roles):
        """
        assigned_roles: dict {agent: role}
        """

        roles = list(assigned_roles.values())

        for i in range(len(roles)):
            for j in range(i + 1, len(roles)):
                a, b = roles[i], roles[j]

                key = tuple(sorted((a, b)))

                if key not in self.role_graph:
                    self.role_graph[key] = 0

                self.role_graph[key] += 1