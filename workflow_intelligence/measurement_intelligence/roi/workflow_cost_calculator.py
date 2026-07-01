class WorkflowCostCalculator:

    def calculate(

        self,

        frequency,

        avg_duration,

        hourly_rate=25

    ):

        monthly_hours = (

            frequency
            *
            avg_duration

        ) / 3600

        monthly_cost = (

            monthly_hours
            *
            hourly_rate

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