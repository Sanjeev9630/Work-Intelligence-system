class HumanROICalculator:

    def calculate(

        self,

        current_cost,

        future_cost,

        capacity_hours

    ):

        recovered = (

            current_cost -
            future_cost

        )

        if future_cost == 0:

            roi = 0

        else:

            roi = (

                recovered /
                future_cost

            ) * 100

        return {

            "hours_recovered":

                round(
                    capacity_hours,
                    2
                ),

            "cost_recovered":

                round(
                    recovered,
                    2
                ),

            "human_roi":

                round(
                    roi,
                    2
                )

        }