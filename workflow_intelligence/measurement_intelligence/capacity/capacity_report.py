class CapacityReport:

    def print_report(

        self,

        leaks,

        capacity_cost,

        human_roi
    ):

        print()
        print("=" * 50)
        print("2. MEASURE HUMAN ROI")
        print("=" * 50)

        print()

        print(
            f"Manual Handoffs: "
            f"{leaks['manual_handoffs']}"
        )

        print(
            f"Duplicate Work: "
            f"{leaks['duplicate_work']}"
        )

        # print(
        #     f"Waiting Steps: "
        #     f"{leaks['waiting_steps']}"
        # )

        print()

        print(
            f"Monthly Hours Lost: "
            f"{capacity_cost['monthly_hours_lost']}"
        )

        print(
            f"Monthly Cost Lost: "
            f"${capacity_cost['monthly_cost_lost']}"
        )

        print()

        # print(
        #     f"Recovered Cost: "
        #     f"${human_roi['cost_recovered']}"
        # )

        # print(
        #     f"Human ROI: "
        #     f"{human_roi['human_roi']}%"
        # )

        print("Top Capacity Leaks:")
        print()
        print(leaks)