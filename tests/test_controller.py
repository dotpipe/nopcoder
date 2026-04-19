import unittest

from controller_runtime import build_system


class TestController(unittest.TestCase):

    def test_run_cycle(self):

        system = build_system()

        output = system.run_cycle_live(
            goal="test",
            input_text="observe"
        )

        self.assertIn("results", output)
        self.assertIn("world", output)


if __name__ == "__main__":
    unittest.main()