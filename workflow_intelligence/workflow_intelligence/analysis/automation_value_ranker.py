from workflow_intelligence.analysis.opportunity_analyzer import OpportunityAnalyzer


class AutomationValueRanker:

    def rank(self, archetypes):

        analyzer = OpportunityAnalyzer()

        ranked = []

        max_frequency = max(a["frequency"] for a in archetypes)

        max_duration = max(a["avg_duration"] for a in archetypes)

        for a in archetypes:

            opportunity = analyzer.analyze(a["pattern"])

            frequency_score = (a["frequency"] / max_frequency) * 100

            duration_score = (a["avg_duration"] / max_duration) * 100

            failure_score = (1 - a["avg_success"]) * 100

            automation_value = (
                frequency_score * 0.30 +
                duration_score * 0.25 +
                failure_score * 0.25 +
                opportunity["automation_potential"] * 0.20
            )

            ranked.append({
                **a,
                "automation_value": round(automation_value,2)
            })

        return sorted(
            ranked,
            key=lambda x: x["automation_value"],
            reverse=True
        )