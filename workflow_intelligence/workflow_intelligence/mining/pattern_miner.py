from collections import defaultdict

class PatternMiner:

    def mine(self, workflows):

        patterns = defaultdict(list)

        for wf in workflows:

            key = (wf.industry,tuple(wf.steps))

            patterns[key].append(wf)

        result = {}

        for key, executions in patterns.items():

            frequency = len(executions)

            avg_success = (
                sum(x.success_rate for x in executions)
                / frequency
            )

            avg_duration = (
                sum(x.duration for x in executions)
                / frequency
            )

            result[key] = {
                "industry": key[0],
                "frequency": frequency,
                "avg_success": avg_success,
                "avg_duration": avg_duration
            }

        return result