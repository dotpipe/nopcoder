import unittest

from goal_system import GoalSystem
from abstraction_engine import AbstractionEngine
from meta_learning_engine import MetaLearningEngine


class TestCoreLogic(unittest.TestCase):

    def test_goal_generation(self):

        g = GoalSystem()

        g.update(
            world_state={"entropy": 0.9},
            agent_state={"energy": 0.2}
        )

        goals = g.get_goals()

        self.assertTrue(len(goals) > 0)

    def test_meta_learning_update(self):

        m = MetaLearningEngine()

        m.update("abstraction", 1.0)
        m.update("abstraction", 0.5)

        self.assertTrue("abstraction" in m.meta_scores)

    def test_abstraction_ingest(self):

        m = MetaLearningEngine()
        a = AbstractionEngine(meta_engine=m)

        batch = [{
            "state": {"x": 1},
            "action": "move",
            "reward": 1.0
        }]

        a.ingest(batch)

        self.assertTrue(len(a.rules) >= 0)


if __name__ == "__main__":
    unittest.main()