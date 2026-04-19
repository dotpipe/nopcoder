from bootstrap import build_system
from society_ui import SocietyUI


def main():

    controller = build_system({
        "llm": {
            "gpt": {
                "provider": "openai",
                "model": "gpt-4o-mini",
                "api_key": ""
            }
        },
        "memory_file": "memory.json",
        "agents": [
            {"name": "Analyst", "mode": "honest"},
            {"name": "Adversary", "mode": "adversarial"},
            {"name": "Synthesizer", "mode": "honest"}
        ]
    })

    ui = SocietyUI(controller)

    ui.run(
        goal="Analyze and decide best action",
        input_text="entropy variable energy"
    )


if __name__ == "__main__":
    main()