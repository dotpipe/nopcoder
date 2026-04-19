from controller_runtime import build_system
from behavior_metrics import BehaviorMetrics


def main():

    system = build_system()
    metrics = BehaviorMetrics()

    print("\n🧠 RUNNING BEHAVIOR ANALYSIS\n")

    for step in range(20):

        output = system.run_cycle_live(
            goal="analysis",
            input_text="observe"
        )

        metrics.log_step(output)

        print(f"\n--- STEP {step} ---")
        print("Reward:", sum(output["results"].values()))
        print("World:", output["world"])

    print("\n📊 FINAL SYSTEM SIGNALS")

    print("Stability:", metrics.stability())
    print("Reward Trend:", metrics.reward_trend())


if __name__ == "__main__":
    main()