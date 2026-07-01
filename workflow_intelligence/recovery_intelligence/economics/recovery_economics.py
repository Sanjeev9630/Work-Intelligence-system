class RecoveryEconomics:

    def calculate(

        self,

        strategy
    ):

        monthly_hours = (

            strategy["avg_duration"]

            *

            strategy["frequency"]

        ) / 3600

        monthly_cost = (

            strategy["avg_cost"]

            *

            strategy["frequency"]
        )

        return {

            "monthly_hours":
                round(
                    monthly_hours,
                    2
                ),

            "monthly_cost":
                round(
                    monthly_cost,
                    2
                )
        }