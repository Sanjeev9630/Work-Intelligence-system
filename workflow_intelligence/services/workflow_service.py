from workflow_intelligence.mining.pattern_miner import PatternMiner
from workflow_intelligence.archetypes.archetype_discovery import ArchetypeDiscovery

from workflow_intelligence.analysis.automation_value_ranker import (
    AutomationValueRanker
)

from workflow_intelligence.recommendations.workflow_recommender import (
    WorkflowRecommender
)

from workflow_intelligence.recommendations.workflow_transformer import (
    WorkflowTransformer
)

from workflow_intelligence.recommendations.success_predictor import (
    SuccessPredictor
)

from workflow_intelligence.analysis.opportunity_analyzer import (
    OpportunityAnalyzer
)

from workflow_intelligence.blueprint.agent_namer import (
    AgentNamer
)

from workflow_intelligence.evaluation.time_savings_estimator import (
    TimeSavingsEstimator
)

from workflow_intelligence.blueprint.agent_roi_estimator import (
    AgentROIEstimator
)

from workflow_intelligence.blueprint.blueprint_builder import (
    BlueprintBuilder
)

from workflow_intelligence.evaluation.workflow_comparison import (
    WorkflowComparison
)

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

from measurement_intelligence.roi.human_roi_calculator import (
    HumanROICalculator
)

from measurement_intelligence.industry.workflow_metrics_builder import (
    WorkflowMetricsBuilder
)

from measurement_intelligence.industry.industry_metrics_aggregator import (
    IndustryMetricsAggregator
)

class WorkflowService:

    def run(self, workflows, industry=None):

        patterns = PatternMiner().mine(workflows)

        archetypes = (
            ArchetypeDiscovery()
            .discover_archetypes(patterns)
        )

        industry_metrics = (
            WorkflowMetricsBuilder()
            .build(archetypes)
        )

        if industry:
            industry_metrics = [
                x
                for x in industry_metrics
                if x["industry"] == industry
            ]

        industry_summary = (
            IndustryMetricsAggregator()
            .aggregate(industry_metrics)
        )            

        ranked = (
            AutomationValueRanker()
            .rank(archetypes)
        )

        if industry:
            ranked = [
                x
                for x in ranked
                if x["industry"] == industry
            ]
        if not ranked:
            return None
            
        top = ranked[0]

        recommended = (
            WorkflowRecommender()
            .recommend(
                top["pattern"],
                top["industry"],
                archetypes
            )
        )

        transformed = (
            WorkflowTransformer()
            .transform(
                top["pattern"]
            )
        )

        prediction = (
            SuccessPredictor()
            .predict(
                top["industry"],
                transformed,
                patterns
            )
        )

        current_cost = (

            WorkflowCostCalculator()
            .calculate(

                frequency=
                    top["frequency"],

                avg_duration=
                    top["avg_duration"]
            )
        )

        improved_cost = (

            WorkflowCostCalculator()
            .calculate(

                frequency=
                    top["frequency"],

                avg_duration=
                    prediction[
                        "predicted_duration"
                    ]
            )
        )

        roi_metrics = (

            WorkflowROIEstimator()
            .estimate(

                current_cost[
                    "monthly_cost"
                ],

                improved_cost[
                    "monthly_cost"
                ]
            )
        )

        opportunity = (
            OpportunityAnalyzer()
            .analyze(
                top["pattern"]
            )
        )

        leaks = (

            CapacityLeakAnalyzer()
            .analyze(top)
        )

        capacity_cost = (

            CapacityCostEstimator()
            .estimate(

                leaks,

                workflow_frequency=
                    top["frequency"],

                avg_duration=
                    top["avg_duration"]
            )
        )

        human_roi = (
            HumanROICalculator()
            .calculate(

                current_cost["monthly_cost"],

                improved_cost["monthly_cost"],

                capacity_cost["monthly_hours_lost"]
            )
        )

        agent_name = (
            AgentNamer()
            .name_agent(
                top["pattern"]
            )
        )

        customer_reach = max(
            1,
            top["frequency"] // 5
        )

        savings = (
            TimeSavingsEstimator()
            .estimate_savings(
                frequency=top["frequency"],
                avg_duration=top["avg_duration"]
            )
        )

        roi_score = (
            AgentROIEstimator()
            .estimate_opportunity_score(
                frequency=top["frequency"],
                success_rate=top["avg_success"],
                customer_reach=customer_reach
            )
        )

        blueprint = (
            BlueprintBuilder()
            .build(
                agent_name,
                transformed
            )
        )

        comparison = (
            WorkflowComparison()
            .compare(
                current_success=top["avg_success"] * 100,
                current_duration=top["avg_duration"],
                predicted_success=prediction["predicted_success"],
                predicted_duration=prediction["predicted_duration"]
            )
        )

        return {
            "top": top,
            "recommended": recommended,
            "transformed": transformed,
            "prediction": prediction,
            "opportunity": opportunity,
            "agent_name": agent_name,
            "customer_reach": customer_reach,
            "estimated_savings": savings,
            "opportunity_score": roi_score,
            "blueprint": blueprint,
            "comparison": comparison,
            "current_cost": current_cost,
            "improved_cost": improved_cost,
            "roi_metrics": roi_metrics,
            "leaks": leaks,
            "capacity_cost": capacity_cost,
            "human_roi": human_roi,
            "industry_metrics": industry_metrics,
            "industry_summary": industry_summary,
        }
    