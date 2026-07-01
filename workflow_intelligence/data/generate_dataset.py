import json
import random

workflows = []

industry_patterns = {

    "sales": [

        {
            "good": [
                "lead_search",
                "enrichment",
                "crm_update",
                "sequence_start"
            ],

            "bad": [
                "lead_search",
                "spreadsheet",
                "crm_update",
                "spreadsheet",
                "sequence_start"
            ]
        },

        {
            "good": [
                "inbound_lead",
                "qualification",
                "crm_update",
                "meeting_book"
            ],

            "bad": [
                "inbound_lead",
                "spreadsheet",
                "qualification",
                "spreadsheet",
                "meeting_book"
            ]
        },

        {
            "good": [
                "account_research",
                "contact_lookup",
                "crm_update",
                "outreach_send"
            ],

            "bad": [
                "account_research",
                "spreadsheet",
                "contact_lookup",
                "spreadsheet",
                "outreach_send"
            ]
        },

        {
            "good": [
                "opportunity_review",
                "pipeline_update",
                "forecast_generate"
            ],

            "bad": [
                "opportunity_review",
                "spreadsheet",
                "pipeline_update",
                "spreadsheet",
                "forecast_generate"
            ]
        },

        {
            "good": [
                "proposal_create",
                "approval_check",
                "proposal_send"
            ],

            "bad": [
                "proposal_create",
                "spreadsheet",
                "approval_check",
                "spreadsheet",
                "proposal_send"
            ]
        }
    ],

    "recruiting": [

        {
            "good": [
                "candidate_search",
                "resume_parse",
                "ats_update",
                "outreach_send"
            ],

            "bad": [
                "candidate_search",
                "spreadsheet",
                "ats_update",
                "spreadsheet",
                "outreach_send"
            ]
        },

        {
            "good": [
                "resume_receive",
                "candidate_score",
                "ats_update"
            ],

            "bad": [
                "resume_receive",
                "spreadsheet",
                "candidate_score",
                "spreadsheet",
                "ats_update"
            ]
        },

        {
            "good": [
                "interview_schedule",
                "calendar_sync",
                "candidate_notify"
            ],

            "bad": [
                "interview_schedule",
                "spreadsheet",
                "calendar_sync",
                "spreadsheet",
                "candidate_notify"
            ]
        },

        {
            "good": [
                "reference_check",
                "feedback_collect",
                "decision_update"
            ],

            "bad": [
                "reference_check",
                "spreadsheet",
                "feedback_collect",
                "spreadsheet",
                "decision_update"
            ]
        },

        {
            "good": [
                "offer_prepare",
                "approval_check",
                "offer_send"
            ],

            "bad": [
                "offer_prepare",
                "spreadsheet",
                "approval_check",
                "spreadsheet",
                "offer_send"
            ]
        }
    ],

    "customer_support": [

        {
            "good": [
                "ticket_lookup",
                "knowledge_search",
                "response_generate",
                "ticket_close"
            ],

            "bad": [
                "ticket_lookup",
                "spreadsheet",
                "response_generate",
                "spreadsheet",
                "ticket_close"
            ]
        },

        {
            "good": [
                "ticket_triage",
                "priority_assign",
                "agent_route"
            ],

            "bad": [
                "ticket_triage",
                "spreadsheet",
                "priority_assign",
                "spreadsheet",
                "agent_route"
            ]
        },

        {
            "good": [
                "bug_report",
                "engineering_sync",
                "customer_update"
            ],

            "bad": [
                "bug_report",
                "spreadsheet",
                "engineering_sync",
                "spreadsheet",
                "customer_update"
            ]
        },

        {
            "good": [
                "refund_request",
                "policy_check",
                "refund_approve"
            ],

            "bad": [
                "refund_request",
                "spreadsheet",
                "policy_check",
                "spreadsheet",
                "refund_approve"
            ]
        },

        {
            "good": [
                "sla_review",
                "escalation_check",
                "ticket_close"
            ],

            "bad": [
                "sla_review",
                "spreadsheet",
                "escalation_check",
                "spreadsheet",
                "ticket_close"
            ]
        }
    ],

    "customer_success": [

        {
            "good": [
                "account_lookup",
                "health_check",
                "crm_update",
                "followup_send"
            ],

            "bad": [
                "account_lookup",
                "spreadsheet",
                "crm_update",
                "spreadsheet",
                "followup_send"
            ]
        },

        {
            "good": [
                "renewal_review",
                "usage_analysis",
                "renewal_outreach"
            ],

            "bad": [
                "renewal_review",
                "spreadsheet",
                "usage_analysis",
                "spreadsheet",
                "renewal_outreach"
            ]
        },

        {
            "good": [
                "nps_collect",
                "feedback_analysis",
                "crm_update"
            ],

            "bad": [
                "nps_collect",
                "spreadsheet",
                "feedback_analysis",
                "spreadsheet",
                "crm_update"
            ]
        },

        {
            "good": [
                "onboarding_review",
                "task_check",
                "customer_followup"
            ],

            "bad": [
                "onboarding_review",
                "spreadsheet",
                "task_check",
                "spreadsheet",
                "customer_followup"
            ]
        },

        {
            "good": [
                "risk_detection",
                "playbook_trigger",
                "success_outreach"
            ],

            "bad": [
                "risk_detection",
                "spreadsheet",
                "playbook_trigger",
                "spreadsheet",
                "success_outreach"
            ]
        }
    ],

    "operations": [

        {
            "good": [
                "task_collect",
                "validation",
                "system_update",
                "report_generate"
            ],

            "bad": [
                "task_collect",
                "spreadsheet",
                "system_update",
                "spreadsheet",
                "report_generate"
            ]
        },

        {
            "good": [
                "inventory_check",
                "validation",
                "erp_update"
            ],

            "bad": [
                "inventory_check",
                "spreadsheet",
                "validation",
                "spreadsheet",
                "erp_update"
            ]
        },

        {
            "good": [
                "vendor_review",
                "contract_check",
                "approval_update"
            ],

            "bad": [
                "vendor_review",
                "spreadsheet",
                "contract_check",
                "spreadsheet",
                "approval_update"
            ]
        },

        {
            "good": [
                "shipment_track",
                "status_update",
                "report_generate"
            ],

            "bad": [
                "shipment_track",
                "spreadsheet",
                "status_update",
                "spreadsheet",
                "report_generate"
            ]
        },

        {
            "good": [
                "incident_review",
                "root_cause_analysis",
                "action_update"
            ],

            "bad": [
                "incident_review",
                "spreadsheet",
                "root_cause_analysis",
                "spreadsheet",
                "action_update"
            ]
        }
    ],

    "finance": [

        {
            "good": [
                "invoice_lookup",
                "validation",
                "erp_update",
                "payment_process"
            ],

            "bad": [
                "invoice_lookup",
                "spreadsheet",
                "erp_update",
                "spreadsheet",
                "payment_process"
            ]
        },

        {
            "good": [
                "expense_review",
                "policy_check",
                "approval_update"
            ],

            "bad": [
                "expense_review",
                "spreadsheet",
                "policy_check",
                "spreadsheet",
                "approval_update"
            ]
        },

        {
            "good": [
                "payment_reconcile",
                "ledger_update",
                "close_period"
            ],

            "bad": [
                "payment_reconcile",
                "spreadsheet",
                "ledger_update",
                "spreadsheet",
                "close_period"
            ]
        },

        {
            "good": [
                "budget_review",
                "variance_analysis",
                "forecast_update"
            ],

            "bad": [
                "budget_review",
                "spreadsheet",
                "variance_analysis",
                "spreadsheet",
                "forecast_update"
            ]
        },

        {
            "good": [
                "tax_review",
                "document_check",
                "filing_submit"
            ],

            "bad": [
                "tax_review",
                "spreadsheet",
                "document_check",
                "spreadsheet",
                "filing_submit"
            ]
        }
    ]
}

for i in range(10000):

    industry = random.choice(
        list(industry_patterns.keys())
    )

    workflow_family = random.choice(
        industry_patterns[industry]
    )

    workflow_type = random.choices(
        ["good", "bad"],
        weights=[30, 70],
        k=1
    )[0]

    steps = workflow_family[
        workflow_type
    ]

    if workflow_type == "good":

        success = round(
            random.uniform(
                0.92,
                0.99
            ),
            2
        )

        duration = random.randint(
            100,
            180
        )

    else:

        success = round(
            random.uniform(
                0.50,
                0.70
            ),
            2
        )

        duration = random.randint(
            250,
            450
        )

    workflows.append({

        "workflow_id":
            f"wf_{i}",

        "industry":
            industry,

        "steps":
            steps,

        "duration":
            duration,

        "success_rate":
            success
    })

with open(
    "sample_workflows.json",
    "w"
) as f:

    json.dump(
        workflows,
        f,
        indent=2
    )

print(
    f"Generated {len(workflows)} workflows"
)