class MultiAgentSystem:
    def __init__(self, agents, tools, memory, controller):
        self.agents = agents
        self.tools = tools
        self.memory = memory
        self.controller = controller

    def run(self, goal, input_text):
        snapshot = self.memory.snapshot()

        print("\n🧠 PROPOSALS\n")

        proposals = []

        for agent in self.agents:
            output = agent.propose(goal, snapshot, input_text)

            action = output.split("ACTION:")[1].split("REASON:")[0].strip()
            reason = output.split("REASON:")[1].strip()

            proposals.append((agent.name, action))

            print(f"{agent.name} (w={agent.weight:.2f})")
            print("ACTION:", action)
            print("REASON:", reason)
            print()

        print("\n⚖️ DEBATE + SCORING\n")

        results = self.controller.run_debate(proposals)

        winner = self.controller.select_best(results)

        print("\n🏆 WINNER:", winner)

        # -------------------------
        # LEARNING STEP (NEW)
        # -------------------------
        self.controller.update_weights(winner)

        print("\n📊 UPDATED WEIGHTS")
        for a in self.agents:
            print(a.name, "→", round(a.weight, 2))

        # execute winner
        action = next(p for p in proposals if p[0] == winner)[1]

        return self.controller.agents[winner]
