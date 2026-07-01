class RecoveryReport:

    def print_report(

        self,

        strategy,

        prediction,

        auto_heal,

        economics,

        roi

    ):

        print()
        print("=" * 50)
        print("4. HUMAN RECOVERY INTELLIGENCE")
        print("=" * 50)

        print(
            f"Failure: "
            f"{strategy['failure']}"
        )

        print()

        print("Best Recovery:")

        print(
            "\n↓\n".join(
                strategy["strategy"]
            )
        )

        print()

        print(
            f"Recovery Success: "
            f"{round(strategy['avg_success']*100,2)}%"
        )

        print(
            f"Monthly Recovery Cost: "
            f"${economics['monthly_cost']}"
        )

        print(
            f"Frequency: "
            f"{strategy['frequency']}"
        )

        # print(
        #     f"Average Recovery Time: "
        #     f"{round(strategy['avg_duration'])} sec"
        # )

        # print(
        #     f"Confidence: "
        #     f"{round(prediction['confidence']*100,2)}%"
        # )

        print()

        print("Auto-Heal Candidate:")

        print("\n↓\n".join(auto_heal["auto_heal_steps"]))

        # print()

        # print(
        #     f"Avg Recovery Time: "
        #     f"{round(strategy['avg_duration'])} sec"
        # )

        # print(
        #     f"Avg Recovery Cost: "
        #     f"${round(strategy['avg_cost'],2)}"
        # )

        # print()

        # print(
        #     f"Monthly Hours Lost: "
        #     f"{economics['monthly_hours']}"
        # )


        print()

        # print(
        #     f"Auto-Heal Savings: "
        #     f"{roi['hours_saved']} hrs"
        # )

        print(
            f"Potential Savings: "
            f"${roi['cost_saved']}"
        )