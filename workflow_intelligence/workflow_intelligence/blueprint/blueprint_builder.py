class BlueprintBuilder:

    def build(
        self,
        agent_name,
        pattern
    ):

        trigger = self._detect_trigger(
            pattern
        )

        steps = []

        for step in pattern:

            steps.append({

                "action": step,

                "retry": True,

                "timeout": 30
            })

        return {

            "agent_name": agent_name,

            "trigger": trigger,

            "steps": steps
        }

    def _detect_trigger(
        self,
        pattern
    ):

        first_step = pattern[0]

        mapping = {

            "lead_search":
                "new_lead",

            "linkedin_search":
                "new_candidate",

            "ticket_receive":
                "new_ticket",

            "invoice_receive":
                "new_invoice"
        }

        return mapping.get(
            first_step,
            "workflow_start"
        )