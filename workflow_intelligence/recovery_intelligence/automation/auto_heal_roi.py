class AutoHealROI:

    def estimate(

        self,

        economics,

        automation_rate=0.8

    ):

        recovered_hours = (

            economics[
                "monthly_hours"
            ]

            *

            automation_rate
        )

        recovered_cost = (

            economics[
                "monthly_cost"
            ]

            *

            automation_rate
        )

        return {

            "hours_saved":
                round(
                    recovered_hours,
                    2
                ),

            "cost_saved":
                round(
                    recovered_cost,
                    2
                )
        }