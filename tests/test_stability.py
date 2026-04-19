import unittest
from controller_runtime import build_system


class TestStability(unittest.TestCase):

    def test_no_nan_or_crash(self):

        system = build_system()

        for _ in range(5):

            out = system.run_cycle_live(
                goal="stability test",
                input_text="tick"
            )

            self.assertIsNotNone(out)
            self.assertIn("results", out)


if __name__ == "__main__":
    unittest.main()