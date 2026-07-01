class CapacityLeakAnalyzer:

    def analyze(
        self,
        workflow
    ):

        steps = workflow["pattern"]

        manual_handoffs = sum(

            1

            for step in steps

            if step in [

                "spreadsheet",
                "copy_paste",
                "manual_review"
            ]
        )

        duplicate_work = (

            len(steps)
            -
            len(set(steps))
        )

        waiting_steps = sum(

            1

            for step in steps

            if step in [

                "approval_wait",
                "email_followup_wait"
            ]
        )

        return {

            "manual_handoffs":
                manual_handoffs,

            "duplicate_work":
                duplicate_work,

            "waiting_steps":
                waiting_steps
        }