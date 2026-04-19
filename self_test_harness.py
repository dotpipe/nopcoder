import unittest
import copy
import io
import sys


class SelfTestHarness:
    """
    Runs unit tests internally before applying system changes.
    """

    def __init__(self, test_module_name="tests"):

        self.test_module_name = test_module_name

    # =====================================================
    # RUN FULL TEST SUITE
    # =====================================================
    def run_tests(self):

        loader = unittest.TestLoader()
        suite = loader.discover(self.test_module_name)

        buffer = io.StringIO()
        runner = unittest.TextTestRunner(stream=buffer, verbosity=2)

        result = runner.run(suite)

        return {
            "success": result.wasSuccessful(),
            "failures": len(result.failures),
            "errors": len(result.errors),
            "report": buffer.getvalue()
        }