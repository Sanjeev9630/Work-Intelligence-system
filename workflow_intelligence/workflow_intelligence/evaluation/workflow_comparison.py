class WorkflowComparison:

    def compare(
        self,
        current_success,
        current_duration,
        predicted_success,
        predicted_duration
    ):

        success_gain = (

            predicted_success

            - current_success

        )

        time_saved = (

            current_duration

            - predicted_duration

        )

        efficiency_gain = (

            time_saved

            / current_duration

        ) * 100

        return {

            "success_gain":

                round(
                    success_gain,
                    2
                ),

            "time_saved":

                round(
                    time_saved,
                    2
                ),

            "efficiency_gain":

                round(
                    efficiency_gain,
                    2
                )
        }