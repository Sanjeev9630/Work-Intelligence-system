from collections import defaultdict


class RecoveryCandidateSelector:

    def select(self, events, industry):

        grouped = defaultdict(int)

        for event in events:

            if event.industry != industry:
                continue

            key = (
                event.workflow_pattern,
                event.failure_type
            )

            grouped[key] += 1

        if not grouped:
            return None

        best = max(
            grouped.items(),
            key=lambda x: x[1]
        )

        return {
            "workflow_pattern": best[0][0],
            "failure_type": best[0][1]
        }