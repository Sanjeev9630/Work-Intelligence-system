class RecoverySuccessPredictor:

    def predict(self, strategy):

        return {

            "expected_success":
                round(
                    strategy["avg_success"]
                    * 100,
                    2
                ),

            "expected_duration":
                round(
                    strategy["avg_duration"],
                    2
                ),

            "confidence":
                min(
                    strategy["frequency"]
                    / 50,
                    1
                )
        }