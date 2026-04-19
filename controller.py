# =========================================================
# CONTROLLER.PY — FULL SYSTEM ORCHESTRATION LAYER (FIXED)
# =========================================================

# ----------------------------
# CORE IMPORTS
# ----------------------------
from llm_society_controller import LLMSocietyController
from cognitive_stack import CognitiveStack
from world_model import WorldModel
from learning_world_model import LearningWorldModel
from goal_system import GoalSystem

from scene_graph import SceneGraph
from visual_mapper import VisualMapper
from game_compiler import GameCompiler

from perception_encoder import PerceptionEncoder
from feedback_loop import FeedbackLoop
from live_sync import LiveSync

from abstraction_engine import AbstractionEngine
from experience_buffer import ExperienceBuffer
from strategy_router import StrategyRouter
from cultural_layer import CulturalLayer

from meta_learning_engine import MetaLearningEngine
from learning_feedback_router import LearningFeedbackRouter

from agent_identity import AgentIdentity
from narrative_memory import NarrativeMemory

from self_modifying_core import SelfModifyingCore
from self_test_harness import SelfTestHarness
from safe_evolution_gate import SafeEvolutionGate
from agent_controller import AgentController

# =========================================================
# CONTROLLER
# =========================================================

class Controller:

    def __init__(
        self,
        agents,
        llm_models,
        spatial_world,
        physics_engine,
        ir_engine,
        evaluator,
        memory
    ):

        # ----------------------------
        # CORE SYSTEMS
        # ----------------------------
        self.agents = {a.name: a for a in agents}
        self.memory = memory
        self.agent_controller = AgentController()
        # ----------------------------
        # WORLD SYSTEM
        # ----------------------------
        self.spatial_world = spatial_world
        self.physics = physics_engine

        # ----------------------------
        # IR + EVAL
        # ----------------------------
        self.ir_engine = ir_engine
        self.base_evaluator = evaluator

        # ----------------------------
        # LLM SOCIETY
        # ----------------------------
        self.llm_society = LLMSocietyController(llm_models)

        # ----------------------------
        # WORLD MODEL
        # ----------------------------
        self.world_model = LearningWorldModel()

        # ----------------------------
        # GOALS
        # ----------------------------
        self.goal_systems = {
            a.name: GoalSystem() for a in agents
        }

        # ----------------------------
        # SCENE / VISUAL / GAME
        # ----------------------------
        self.scene_graph = SceneGraph()
        self.visual_mapper = VisualMapper()
        self.game_compiler = GameCompiler()

        # ----------------------------
        # PERCEPTION LOOP
        # ----------------------------
        self.encoder = PerceptionEncoder()
        self.feedback = FeedbackLoop(self.agents)
        self.live_sync = LiveSync(self, self.encoder, self.feedback)

        # ----------------------------
        # LEARNING SYSTEMS
        # ----------------------------
        self.experience_buffer = ExperienceBuffer()

        self.meta_engine = MetaLearningEngine()
        self.abstraction_engine = AbstractionEngine(meta_engine=self.meta_engine)

        self.strategy_router = StrategyRouter(self.abstraction_engine)
        self.cultural_layer = CulturalLayer()

        self.meta_feedback = LearningFeedbackRouter(self.meta_engine)

        # ----------------------------
        # IDENTITY SYSTEM
        # ----------------------------
        self.narrative_memory = NarrativeMemory()

        for a in self.agents.values():
            a.identity = AgentIdentity(a.name)

        # ----------------------------
        # SELF-MODIFICATION (FIXED)
        # ----------------------------

        self.test_harness = SelfTestHarness()
        self.safety_gate = SafeEvolutionGate(self, self.test_harness)

        self.self_mod_core = SelfModifyingCore(
            self,
            self.test_harness,
            self.safety_gate
        )

        # ----------------------------
        # STEP COUNTER
        # ----------------------------
        self.global_step = 0

    def run_agent_decision(self, agent, perception):

        goals = self.goal_systems[agent.name].get_goals()

        if "restore_energy" in goals:
            if perception.get("energy", 1.0) < 0.5:
                return "move"

        if "explore_environment" in goals:
            return "explore"

        return "idle"
    
    # =========================================================
    # MAIN LOOP
    # =========================================================

    def run_cycle_live(self, goal, input_text):

        # ----------------------------
        # WORLD + RENDER LOOP
        # ----------------------------
        render_output = self.live_sync.tick()
        world_state = self.spatial_world.snapshot()

        # ----------------------------
        # UPDATE GOALS
        # ----------------------------
        for name, agent in self.agents.items():

            self.goal_systems[name].update(
                world_state,
                agent.state
            )

        # ----------------------------
        # AGENT LOOP
        # ----------------------------
        results = {}

        for name, agent in self.agents.items():

            goals = self.goal_systems[name].get_goals()
            perception = agent.state.get("perception", {})

            strategy = self.strategy_router.select(perception)

            team = self.llm_society.form_team("reasoning")

            prompt = f"""
Goal: {goal}
Agent Goals: {goals}
Strategy: {strategy}
Perception: {perception}
"""

            outputs = [m.generate(prompt) for m in team]
            program = max(outputs, key=len)

            self.ir_engine.load_program(program)
            self.ir_engine.run()

            result = self.base_evaluator.evaluate(self.ir_engine)

            results[name] = result

            # ----------------------------
            # EXPERIENCE
            # ----------------------------
            self.experience_buffer.add(
                perception,
                program,
                result,
                world_state
            )

            # ----------------------------
            # IDENTITY
            # ----------------------------
            event = {
                "action": program,
                "reward": result,
                "importance": abs(result)
            }

            agent.identity.update(event)

            self.narrative_memory.store(
                name,
                agent.identity.narrative
            )

        # ----------------------------
        # ABSTRACTION
        # ----------------------------
        self.abstraction_engine.ingest(
            self.experience_buffer.sample()
        )

        # ----------------------------
        # CULTURE
        # ----------------------------
        self.cultural_layer.update(
            self.abstraction_engine.get_strategies()
        )

        # ----------------------------
        # META LEARNING
        # ----------------------------
        avg_reward = sum(results.values()) / max(1, len(results))

        reward = avg_reward  # or per-agent reward

        strategy = self.strategy_router.select(perception)

        strategy_id = strategy.get("id")

        if strategy_id:
            self.abstraction_engine.reinforce(strategy_id, reward)
            
        self.meta_feedback.update(
            "abstraction",
            avg_reward
        )

        # ----------------------------
        # SELF-MODIFICATION
        # ----------------------------
        self.self_mod_core.apply_best()

        # ----------------------------
        # STEP ADVANCE
        # ----------------------------
        self.global_step += 1

        # ----------------------------
        # OUTPUT
        # ----------------------------
        return {
            "render": render_output,
            "results": results,
            "world": world_state,
            "step": self.global_step
        }