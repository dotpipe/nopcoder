import subprocess
import tempfile
import os


class CodeValidator:
    """
    Executes generated code safely (limited scope).
    """

    def __init__(self):
        pass

    def validate(self, language, code):
        if language == "python":
            return self._run_python(code)

        if language == "javascript":
            return self._run_node(code)

        # fallback: static validation only
        return {"success": False, "error": "no executor"}

    # -----------------------------
    def _run_python(self, code):
        try:
            with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False) as f:
                f.write(code)
                path = f.name

            result = subprocess.run(
                ["python", path],
                capture_output=True,
                text=True,
                timeout=2
            )

            os.remove(path)

            return {
                "success": result.returncode == 0,
                "stdout": result.stdout,
                "stderr": result.stderr
            }

        except Exception as e:
            return {"success": False, "error": str(e)}

    # -----------------------------
    def _run_node(self, code):
        try:
            with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as f:
                f.write(code)
                path = f.name

            result = subprocess.run(
                ["node", path],
                capture_output=True,
                text=True,
                timeout=2
            )

            os.remove(path)

            return {
                "success": result.returncode == 0,
                "stdout": result.stdout,
                "stderr": result.stderr
            }

        except Exception as e:
            return {"success": False, "error": str(e)}