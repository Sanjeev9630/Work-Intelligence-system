class WorkflowROIEstimator:

    def estimate(

        self,

        current_cost,

        improved_cost

    ):

        savings = (

            current_cost
            -
            improved_cost
        )

        if improved_cost == 0:

            roi = 0

        else:

            roi = (

                savings
                /
                improved_cost

            ) * 100

        return {

            "cost_saved":
                round(
                    savings,
                    2
                ),

            "roi":
                round(
                    roi,
                    2
                )
        }