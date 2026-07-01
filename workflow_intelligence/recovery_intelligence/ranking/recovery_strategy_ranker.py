class RecoveryStrategyRanker:

    def rank(self, patterns):

        ranked = []

        for key, metrics in patterns.items():

            duration_score = min(
                300 / metrics["avg_duration"],
                1
            )

            score = (

                metrics["avg_success"]
                * 0.5

                +

                min(
                    metrics["frequency"]
                    / 100,
                    1
                ) * 0.3

                +

                duration_score
                * 0.2
            )

            ranked.append({

                "industry":
                    key[0],

                "workflow_pattern":
                    key[1],

                "failure":
                    key[2],

                "strategy":
                    key[3],

                "score":
                    round(score, 4),

                **metrics
            })

        return sorted(

            ranked,

            key=lambda x: x["score"],

            reverse=True
        )