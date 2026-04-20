import subprocess


class LocalLLM:

    def __init__(self, model="codegemma:7b"):

        self.model = model

    def generate(self, prompt):

        result = subprocess.run(
            ["ollama", "run", self.model],
            input=prompt.encode("utf-8"),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )

        return result.stdout.decode("utf-8")