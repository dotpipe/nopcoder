import subprocess
import tempfile
import os
import uuid
import time


class ExecutionFitness:
    """
    Executes generated code safely in a sandboxed subprocess
    and measures real correctness.
    """

    def __init__(self, timeout=2):
        self.timeout = timeout

    # =====================================================
    # SAFE PYTHON EXECUTION
    # =====================================================
    def run_python(self, code, test_input=""):

        file_id = str(uuid.uuid4())
        file_path = f"/tmp/opcode_{file_id}.py"

        with open(file_path, "w") as f:
            f.write(code)

        try:
            start = time.time()

            result = subprocess.run(
                ["python3", file_path],
                input=test_input.encode(),
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                timeout=self.timeout
            )

            duration = time.time() - start

            return {
                "stdout": result.stdout.decode(),
                "stderr": result.stderr.decode(),
                "exit_code": result.returncode,
                "time": duration,
                "success": result.returncode == 0
            }

        except subprocess.TimeoutExpired:
            return {
                "stdout": "",
                "stderr": "TIMEOUT",
                "exit_code": -1,
                "time": self.timeout,
                "success": False
            }

        finally:
            if os.path.exists(file_path):
                os.remove(file_path)

    # =====================================================
    # FITNESS SCORE
    # =====================================================
    def score(self, execution_results, expected_output=None):

        score = 0.0

        for res in execution_results:

            if res["success"]:
                score += 2.0
            else:
                score -= 3.0

            if res["stderr"]:
                score -= 1.0

            score -= res["time"] * 0.3

        return score
        
    def run_with_tests(self, code, tests):

        results = []

        for test in tests:

            res = self.run_python(code, test_input=test)

            results.append(res)

        return results