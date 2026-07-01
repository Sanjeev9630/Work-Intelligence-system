class OutcomeReport:

    def generate(

        self,

        current,

        improved,

        roi

    ):

        print()

        print("=" * 50)

        print("6. BUSINESS IMPACT")

        print("=" * 50)

        print()

        print(

            f"Current Cost: "
            f"${current['monthly_cost']}"

        )

        print(

            f"Improved Cost: "
            f"${improved['monthly_cost']}"

        )

        print()

        print(

            f"Monthly Savings: "
            f"${roi['cost_saved']}"

        )

        print(

            f"ROI: "
            f"{roi['roi']}%"
        )