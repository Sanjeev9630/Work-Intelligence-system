class WorkflowTransformer:

    REPLACEMENTS = {

        "spreadsheet": None,

        "copy_paste": None,

        "manual_review": "ai_review",

        "csv_export": "direct_sync"
    }

    INSERTIONS = {

        "lead_search": [
            "enrichment"
        ],

        "linkedin_search": [
            "crm_lookup"
        ],

        "ticket_receive": [
            "classification"
        ]
    }

    def transform(self, pattern):

        transformed = []

        for step in pattern:

            replacement = self.REPLACEMENTS.get(
                step,
                step
            )

            if replacement:
                transformed.append(
                    replacement
                )

        result = []

        for step in transformed:

            result.append(step)

            if step in self.INSERTIONS:

                for new_step in self.INSERTIONS[step]:

                    if new_step not in result:

                        result.append(
                            new_step
                        )

        return tuple(result)