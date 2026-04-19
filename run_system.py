from controller_runtime import build_system


def main():

    system = build_system()

    print("\n🧠 SYSTEM BOOTED\n")

    for step in range(10):

        output = system.run_cycle_live(
            goal="stabilize environment",
            input_text="observe world state"
        )

        print(f"\n================ STEP {step} ================")
        print("RESULTS:", output["results"])
        print("WORLD ENTROPY:", output["world"].get("entropy"))
        print("STEP:", output["step"])


if __name__ == "__main__":
    main()