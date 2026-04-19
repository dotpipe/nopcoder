class Controller:
    """
    Core cognitive runtime controller:
    orchestrates agents, debate, IR, opcode evolution,
    and emergent language generation.
    """

    def __init__(
        self,
        agents,
        memory,
        debate_engine,
        role_manager,
        llm,
        ir_compiler,
        ir_optimizer,
        ir_engine,
        opcode_registry,
        emergent_language,
        persistent_memory
    ):
        # =====================================================
        # CORE SYSTEMS
        # =====================================================
        self.agents = {a.name: a for a in agents}
        self.memory = memory
        self.debate = debate_engine
        self.role_manager = role_manager
        self.llm = llm

        # =====================================================
        # IR PIPELINE
        # =====================================================
        self.ir_compiler = ir_compiler
        self.ir_optimizer = ir_optimizer
        self.ir_engine = ir_engine

        # =====================================================
        # EVOLUTION SYSTEMS
        # =====================================================
        self.opcode_registry = opcode_registry
        self.emergent_language = emergent_language

        # =====================================================
        # PERSISTENCE
        # =====================================================
        self.persistent_memory = persistent_memory

        # restore previous state
        self.persistent_memory.restore_agent_state(self.agents)
        self.persistent_memory.restore_opcodes(self.opcode_registry)
        self.persistent_memory.restore_role_graph(self.role_manager)

        # =====================================================
        # RUNTIME STATE
        # =====================================================
        self.global_step = 0
        self.session_id = None

    # =========================================================
    # MAIN CYCLE
    # =========================================================
    def run_cycle_live(self, goal, input_text):

        # -----------------------------------------------------
        # SESSION INIT
        # -----------------------------------------------------
        if self.session_id is None:
            self.session_id = self.persistent_memory.new_session(goal)

        snapshot = self.memory.snapshot()

        # -----------------------------------------------------
        # ROLE ASSIGNMENT
        # -----------------------------------------------------
        roles = self.role_manager.assign_roles(self.agents.values())

        # -----------------------------------------------------
        # DEBATE PHASE
        # -----------------------------------------------------
        debate_result = self.debate.run(
            self.agents.values(),
            goal,
            task_type="reasoning"
        )

        scores = self.debate.score(debate_result)
        winner = self.debate.winner(scores)

        # -----------------------------------------------------
        # IR GENERATION PER AGENT
        # -----------------------------------------------------
        programs = {}
        optimized = {}
        traces = {}

        for name, agent in self.agents.items():

            role = roles[name]

            prompt = f"""
Goal: {goal}
Input: {input_text}
Role: {role}
Debate context: {debate_result['outputs'].get(name, {}).get('response','')}
"""

            ir_program = self.ir_compiler.compile(
                agent,
                goal,
                snapshot,
                prompt,
                role
            )

            optimized_program = self.ir_optimizer.optimize(ir_program)

            programs[name] = optimized_program

            traces[name] = [
                f"{p['opcode']} {p.get('arg1','')}"
                for p in optimized_program[:6]
            ]

        # -----------------------------------------------------
        # EXECUTION
        # -----------------------------------------------------
        execution_results = {}

        for name, program in programs.items():

            self.ir_engine.load_program(program)
            self.ir_engine.run()

            result = self.evaluate_execution(self.ir_engine)

            execution_results[name] = result

            # update model routing learning
            for agent in self.agents.values():
                if agent.name == name:
                    agent.model_router.update(
                        agent.model_router.select("ir_generation",
                        list(agent.llm_router.models.keys())),
                        "ir_generation",
                        result["score"]
                    )

        # -----------------------------------------------------
        # OPCODE EVOLUTION
        # -----------------------------------------------------
        for program in programs.values():
            self.opcode_registry.observe(program)
            self.emergent_language.observe(program)

        # -----------------------------------------------------
        # ROLE GRAPH UPDATE
        # -----------------------------------------------------
        self.role_manager.update_graph(roles)

        # -----------------------------------------------------
        # PERSISTENCE
        # -----------------------------------------------------
        self.persistent_memory.store_agent_state(self.agents)
        self.persistent_memory.store_opcodes(self.opcode_registry)
        self.persistent_memory.store_role_graph(self.role_manager)

        self.persistent_memory.log_step(self.session_id, {
            "step": self.global_step,
            "winner": winner,
            "scores": scores
        })

        self.global_step += 1

        # -----------------------------------------------------
        # UI STATE (NCURSES FEED)
        # -----------------------------------------------------
        return {
            "roles": roles,
            "winner": winner,
            "scores": scores,
            "programs": programs,
            "traces": traces,
            "execution": execution_results,
            "opcodes": getattr(self.opcode_registry, "best_map", {}),
            "emergent_functions": self.emergent_language.macro_opcodes
        }

    # =========================================================
    # EXECUTION SCORING
    # =========================================================
    def evaluate_execution(self, cpu):
        score = 0

        score += len(cpu.registers) * 0.5
        score += 2 if cpu.pc > 0 else 0

        if cpu.flags.get("Z"):
            score += 1

        return {
            "score": score,
            "registers": cpu.registers,
            "flags": cpu.flags
        }