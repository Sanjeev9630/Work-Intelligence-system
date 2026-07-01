class SuccessPredictor:

    def predict(
        self,
        industry,
        transformed_pattern,
        patterns
    ):

        lookup_key = (
            industry,
            tuple(transformed_pattern)
        )

        if lookup_key in patterns:

            metrics = patterns[
                lookup_key
            ]

            return {

                "predicted_success":
                    round(
                        metrics[
                            "avg_success"
                        ] * 100,
                        2
                    ),

                "predicted_duration":
                    round(
                        metrics[
                            "avg_duration"
                        ],
                        2
                    ),

                "confidence":
                    min(
                        metrics[
                            "frequency"
                        ] / 100,
                        1.0
                    )
            }

        return {

            "predicted_success": 75,

            "predicted_duration": 200,

            "confidence": 0.2
        }