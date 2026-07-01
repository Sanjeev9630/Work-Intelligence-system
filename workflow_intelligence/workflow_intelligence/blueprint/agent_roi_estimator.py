class AgentROIEstimator:

    def estimate_opportunity_score(
        self,
        frequency,
        success_rate,
        customer_reach
    ):

        frequency_score = min(
            frequency / 500 * 100,
            100
        )

        reach_score = min(
            customer_reach / 100 * 100,
            100
        )

        success_score = success_rate * 100

        return round(

            frequency_score * 0.4 +

            reach_score * 0.2 +

            success_score * 0.4,

            2
        )