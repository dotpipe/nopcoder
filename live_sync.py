class LiveSync:
    """
    Keeps world, cognition, and rendering synchronized.
    """

    def __init__(self, controller, encoder, feedback_loop):

        self.controller = controller
        self.encoder = encoder
        self.feedback_loop = feedback_loop

    # =====================================================
    # FULL SYSTEM TICK
    # =====================================================
    def tick(self):

        # 1. WORLD SNAPSHOT
        world = self.controller.spatial_world.snapshot()

        # 2. SCENE BUILD
        scene = self.controller.scene_graph.build(world)

        # 3. VISUAL MAP
        render = self.controller.visual_mapper.map(scene)

        # 4. PERCEPTION ENCODING
        perception = self.encoder.encode(scene)

        # 5. FEEDBACK INTO AGENTS
        self.feedback_loop.update(perception)

        # 6. RUN AGENT COGNITION
        for agent in self.controller.agents.values():

            perception = agent.state.get("perception", {})

            action = self.controller.run_agent_decision(agent, perception)

            self.controller.agent_controller.act(agent, action)

        return render