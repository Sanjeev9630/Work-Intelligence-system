class CapacityCostEstimator:

    def estimate(

        self,

        leak_info,

        workflow_frequency,

        avg_duration,

        hourly_rate=30
    ):

        leak_score = (

            leak_info[
                "manual_handoffs"
            ] * 15

            +

            leak_info[
                "duplicate_work"
            ] * 20

            +

            leak_info[
                "waiting_steps"
            ] * 10
        )

        waste_per_run = leak_score

        monthly_seconds_lost = (

            waste_per_run
            *
            workflow_frequency
        )

        monthly_hours_lost = (

            monthly_seconds_lost
            / 3600
        )

        monthly_cost_lost = (

            monthly_hours_lost
            * hourly_rate
        )

        return {

            "waste_per_run":
                round(
                    waste_per_run,
                    2
                ),

            "monthly_hours_lost":
                round(
                    monthly_hours_lost,
                    2
                ),

            "monthly_cost_lost":
                round(
                    monthly_cost_lost,
                    2
                )
        }