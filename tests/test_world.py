import unittest
from runtime_mocks import MockWorld, MockPhysics


class TestWorld(unittest.TestCase):

    def test_world_snapshot(self):

        w = MockWorld()

        snap = w.snapshot()

        self.assertIn("rooms", snap)

    def test_physics_step(self):

        p = MockPhysics()

        # should not crash
        p.step()


if __name__ == "__main__":
    unittest.main()