class AgentNamer:

    RULES = {

        "lead_search":
            "Lead Enrichment Agent",

        "candidate_search":
            "Recruiting Assistant Agent",

        "ticket_lookup":
            "Support Resolution Agent",

        "account_lookup":
            "Customer Success Agent",

        "invoice_lookup":
            "Invoice Processing Agent",

        "task_collect":
            "Operations Automation Agent"
    }

    def name_agent(
        self,
        pattern
    ):

        first_step = pattern[0]
        return self.RULES.get(
            first_step,
            "Workflow Automation Agent"
        )