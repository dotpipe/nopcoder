import subprocess
import threading

class Plugin:
    def on_load(self, engine):
        engine.events.subscribe(self.handle_event)

    def handle_event(self, event):

        if event["type"] != "npc_interaction":
            return

        a = event["a"]
        b = event["b"]

        prompt = f"""
Two NPCs interact:

{a['name']} (mood {a['mood']})
{b['name']} (mood {b['mood']})

Return a short natural exchange.
"""

        def run():
            try:
                r = subprocess.run(
                    ["ollama", "run", "phi3:mini"],
                    input=prompt.encode(),
                    stdout=subprocess.PIPE,
                    timeout=6
                )
                text = r.stdout.decode(errors="ignore")
            except:
                text = "..."

            a["memory"].append(text)
            b["memory"].append(text)

        threading.Thread(target=run, daemon=True).start()