from measurement_intelligence.roi.workflow_cost_calculator import (
    WorkflowCostCalculator
)

from measurement_intelligence.roi.workflow_roi_estimator import (
    WorkflowROIEstimator
)

from measurement_intelligence.capacity.capacity_leak_analyzer import (
    CapacityLeakAnalyzer
)

from measurement_intelligence.capacity.capacity_cost_estimator import (
    CapacityCostEstimator
)


class WorkflowMetricsBuilder:

    def build(
        self,
        archetypes
    ):

        results = []

        for workflow in archetypes:

            cost = (

                WorkflowCostCalculator()

                .calculate(

                    frequency=
                        workflow["frequency"],

                    avg_duration=
                        workflow["avg_duration"]
                )
            )

            leaks = (

                CapacityLeakAnalyzer()

                .analyze(
                    workflow
                )
            )

            capacity = (

                CapacityCostEstimator()

                .estimate(

                    leaks,

                    workflow_frequency=
                        workflow["frequency"],

                    avg_duration=
                        workflow["avg_duration"]
                )
            )

            roi = (

                WorkflowROIEstimator()

                .estimate(

                    cost["monthly_cost"],

                    cost["monthly_cost"] * 0.4
                )
            )

            results.append({

                "industry":
                    workflow["industry"],

                "pattern":
                    workflow["pattern"],

                "frequency":
                    workflow["frequency"],

                "monthly_cost":
                    cost["monthly_cost"],

                "capacity_hours":
                    capacity["monthly_hours_lost"],

                "capacity_cost":
                    capacity["monthly_cost_lost"],

                "roi":
                    roi["roi"]
            })

        return results