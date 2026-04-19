from society_ui import SocietyUI


def main():
    print("🧠 STARTING AGENT SOCIETY UI...\n")

    ui = SocietyUI(controller)

    ui.run(
        goal="Analyze and decide best action",
        input_text="entropy variable energy"
    )


if __name__ == "__main__":
    main()
