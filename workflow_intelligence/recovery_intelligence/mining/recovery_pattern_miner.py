from collections import defaultdict


class RecoveryPatternMiner:

    def mine(self, logs):

        patterns = defaultdict(list)

        for log in logs:

            key = (
                log.industry,
                log.workflow_pattern,
                log.failure_type,
                tuple(log.recovery_steps)
            )

            patterns[key].append(log)

        result = {}

        for key, executions in patterns.items():

            result[key] = {

                "frequency":
                    len(executions),

                "avg_success":
                    sum(
                        x.recovery_success
                        for x in executions
                    )
                    / len(executions),

                "avg_duration":
                    sum(
                        x.recovery_duration
                        for x in executions
                    )
                    / len(executions),

                "avg_cost":
                    sum(

                        (
                            x.recovery_duration
                            / 3600
                        )

                        *

                        x.employee_hourly_rate

                        for x in executions

                    )

                    /

                    len(executions)
            }

        return result