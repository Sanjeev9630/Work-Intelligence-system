class IndustryReport:

    def print_report(

        self,

        industry,

        workflows,

        summary
    ):

        # print("=" * 60)

        # print(
        #     f"APPENDIX: {industry.upper()} INDUSTRY WORKLOADS"
        # )

        # print("=" * 60)

        # for wf in workflows:

        #     print()

        #     print(

        #         "Workflow: "

        #         + " ↓ ".join(
        #             wf["pattern"]
        #         )
        #     )

        #     print(
        #         f"Frequency: "
        #         f"{wf['frequency']}"
        #     )

        #     print(
        #         f"Monthly Cost: "
        #         f"${round(wf['monthly_cost'],2)}"
        #     )

        #     print(
        #         f"Capacity Loss: "
        #         f"{round(wf['capacity_hours'],2)} hrs"
        #     )

        #     print(
        #         f"ROI: "
        #         f"{round(wf['roi'],2)}%"
        #     )

        print()

        print("-" * 60)

        print(
            "INDUSTRY SUMMARY"
        )

        print("-" * 60)

        print(

            f"Workflows: "

            f"{summary['workflow_count']}"
        )

        print(

            f"Total Cost: "

            f"${summary['total_cost']}"
        )

        # print(

        #     f"Total Capacity Loss: "

        #     f"{summary['total_capacity_hours']} hrs"
        # )

        # print(

        #     f"Total Capacity Cost: "

        #     f"${summary['total_capacity_cost']}"
        # )