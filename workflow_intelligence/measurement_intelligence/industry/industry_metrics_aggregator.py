class IndustryMetricsAggregator:

    def aggregate(
        self,
        workflow_metrics
    ):

        return {

            "total_cost":

                round(

                    sum(
                        x["monthly_cost"]
                        for x in workflow_metrics
                    ),

                    2
                ),

            "total_capacity_hours":

                round(

                    sum(
                        x["capacity_hours"]
                        for x in workflow_metrics
                    ),

                    2
                ),

            "total_capacity_cost":

                round(

                    sum(
                        x["capacity_cost"]
                        for x in workflow_metrics
                    ),

                    2
                ),

            "workflow_count":

                len(
                    workflow_metrics
                )
        }