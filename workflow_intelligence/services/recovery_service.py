from recovery_intelligence.mining.recovery_pattern_miner import (
    RecoveryPatternMiner
)

from recovery_intelligence.ranking.recovery_strategy_ranker import (
    RecoveryStrategyRanker
)

from recovery_intelligence.prediction.recovery_success_predictor import (
    RecoverySuccessPredictor
)

from recovery_intelligence.automation.auto_heal_generator import (
    AutoHealGenerator
)

from recovery_intelligence.economics.recovery_economics import (
    RecoveryEconomics
)

from recovery_intelligence.automation.auto_heal_roi import (
    AutoHealROI
)


class RecoveryService:

    def run(

        self,

        events,

        industry,

        workflow_pattern,

        failure_type
    ):

        filtered = [

            e

            for e in events

            if e.industry == industry

            and e.workflow_pattern
                == workflow_pattern

            and e.failure_type
                == failure_type
        ]

        if not filtered:

            return None

        patterns = (

            RecoveryPatternMiner()
            .mine(filtered)
        )

        ranked = (

            RecoveryStrategyRanker()
            .rank(patterns)
        )

        best_strategy = ranked[0]

        prediction = (

            RecoverySuccessPredictor()
            .predict(best_strategy)
        )

        auto_heal = (

            AutoHealGenerator()
            .generate(best_strategy)
        )

        economics = (

            RecoveryEconomics()
            .calculate(
                best_strategy
            )
        )

        roi = (

            AutoHealROI()
            .estimate(
                economics
            )
        )

        return {

            "strategy":
                best_strategy,

            "prediction":
                prediction,

            "auto_heal":
                auto_heal,

            "economics":
                economics,

            "roi":
                roi                
        }