

import json
import random

logs = []

FAILURES = {

    "crm_timeout": [
        "refresh_crm",
        "retry_update"
    ],

    "email_bounce": [
        "verify_email",
        "retry_send"
    ],

    "missing_lead_data": [
        "enrichment_lookup",
        "retry_workflow"
    ],

    "duplicate_record": [
        "merge_records",
        "retry_update"
    ],

    "missing_contact": [
        "find_contact",
        "retry_workflow"
    ],

    "api_rate_limit": [
        "wait_retry",
        "resume_workflow"
    ],

    "invalid_email": [
        "validate_email",
        "find_alternate_email"
    ],

    "permission_denied": [
        "request_access",
        "retry_action"
    ],

    "missing_attachment": [
        "request_attachment",
        "resume_workflow"
    ],

    "calendar_conflict": [
        "reschedule_meeting",
        "notify_attendees"
    ]
}

INDUSTRY_FAILURES = {

    "sales": [

        "missing_lead_data",
        "duplicate_record",
        "invalid_email",
        "email_bounce"
    ],

    "recruiting": [

        "missing_contact",
        "calendar_conflict",
        "invalid_email"
    ],

    "customer_support": [

        "permission_denied",
        "missing_attachment",
        "crm_timeout"
    ],

    "customer_success": [

        "crm_timeout",
        "missing_contact",
        "calendar_conflict"
    ],

    "operations": [

        "api_rate_limit",
        "permission_denied",
        "duplicate_record"
    ],

    "finance": [

        "permission_denied",
        "missing_attachment",
        "duplicate_record"
    ]
}

WORKFLOW_PATTERNS = {

    "sales":
        "lead_search->crm_update",

    "recruiting":
        "candidate_search->ats_update",

    "customer_support":
        "ticket_lookup->ticket_close",

    "customer_success":
        "account_lookup->followup_send",

    "operations":
        "task_collect->report_generate",

    "finance":
        "invoice_lookup->payment_process"
}

RECOVERY_DURATION = {

    "crm_timeout":
        (10, 30),

    "email_bounce":
        (20, 60),

    "missing_lead_data":
        (30, 90),

    "duplicate_record":
        (40, 120),

    "missing_contact":
        (60, 180),

    "api_rate_limit":
        (30, 120),

    "invalid_email":
        (20, 60),

    "permission_denied":
        (120, 300),

    "missing_attachment":
        (60, 240),

    "calendar_conflict":
        (30, 90)
}

RECOVERY_SUCCESS = {

    "crm_timeout":
        (0.90, 1.00),

    "email_bounce":
        (0.70, 0.90),

    "missing_lead_data":
        (0.80, 0.98),

    "duplicate_record":
        (0.85, 1.00),

    "missing_contact":
        (0.60, 0.85),

    "api_rate_limit":
        (0.90, 1.00),

    "invalid_email":
        (0.65, 0.90),

    "permission_denied":
        (0.70, 0.95),

    "missing_attachment":
        (0.75, 0.95),

    "calendar_conflict":
        (0.80, 0.98)
}

for i in range(5000):

    industry = random.choice(
        list(
            INDUSTRY_FAILURES.keys()
        )
    )

    failure_type = random.choice(
        INDUSTRY_FAILURES[
            industry
        ]
    )

    recovery_steps = FAILURES[
        failure_type
    ]

    duration = random.randint(
        *RECOVERY_DURATION[
            failure_type
        ]
    )

    recovery_success = round(

        random.uniform(

            *RECOVERY_SUCCESS[
                failure_type
            ]
        ),

        2
    )

    logs.append({

        "workflow_id":
            f"wf_{i}",

        "industry":
            industry,

        "workflow_pattern":
            WORKFLOW_PATTERNS[
                industry
            ],

        "failure_type":
            failure_type,

        "recovery_steps":
            recovery_steps,

        "recovery_success":
            recovery_success,

        "recovery_duration":
            duration,

        "employee_hourly_rate":
            random.randint(
                35,
                60
            )
    })

with open(
    "recovery_logs.json",
    "w"
) as f:

    json.dump(
        logs,
        f,
        indent=2
    )

print(
    f"Generated {len(logs)} recovery events"
)


# // ----------------------------------------------------------------------------------------------
# // ----------------------------------------------------------------------------------------------
# // ----------------------------------------------------------------------------------------------

# import json
# import random

# logs = []

# industries = [
#     "sales",
#     "recruiting",
#     "support",
#     "customer_success"
# ]

# workflow_patterns = {

#     "sales": [
#         "lead_search->crm_update",
#         "lead_search->enrichment->crm_update"
#     ],

#     "recruiting": [
#         "linkedin_search->crm_lookup",
#         "linkedin_search->enrichment->email_send"
#     ],

#     "support": [
#         "ticket_create->triage->assign",
#         "ticket_create->knowledge_lookup"
#     ],

#     "customer_success": [
#         "health_check->crm_update",
#         "health_check->renewal_sequence"
#     ]
# }

# for i in range(1000):

#     industry = random.choice(
#         industries
#     )

#     workflow_pattern = random.choice(
#         workflow_patterns[industry]
#     )

#     failure_type = random.choice([
#         "missing_lead_data",
#         "crm_timeout",
#         "email_bounce",
#         "login_expired"
#     ])

#     #
#     # GOOD RECOVERIES
#     #

#     if failure_type == "missing_lead_data":

#         recovery_steps = [
#             "enrichment_lookup",
#             "retry_workflow"
#         ]

#         recovery_success = round(
#             random.uniform(
#                 0.90,
#                 0.99
#             ),
#             2
#         )

#         recovery_duration = random.randint(
#             20,
#             60
#         )

#         employee_hourly_rate = random.choice(
#             [25, 35, 50, 75]
#         )

#     elif failure_type == "crm_timeout":

#         recovery_steps = [
#             "refresh_crm",
#             "retry_update"
#         ]

#         recovery_success = round(
#             random.uniform(
#                 0.80,
#                 0.95
#             ),
#             2
#         )

#         recovery_duration = random.randint(
#             30,
#             90
#         )

#         employee_hourly_rate = random.choice(
#             [25, 35, 50, 75]
#         )        

#     elif failure_type == "email_bounce":

#         recovery_steps = [
#             "verify_email",
#             "retry_send"
#         ]

#         recovery_success = round(
#             random.uniform(
#                 0.75,
#                 0.92
#             ),
#             2
#         )

#         recovery_duration = random.randint(
#             30,
#             120
#         )

#         employee_hourly_rate = random.choice(
#             [25, 35, 50, 75]
#         )        

#     else:

#         recovery_steps = [
#             "login_again",
#             "resume_workflow"
#         ]

#         recovery_success = round(
#             random.uniform(
#                 0.85,
#                 0.98
#             ),
#             2
#         )

#         recovery_duration = random.randint(
#             15,
#             45
#         )

#         employee_hourly_rate = random.choice(
#             [25, 35, 50, 75]
#         )        

#     #
#     # inject bad recoveries
#     #

#     if random.random() < 0.25:

#         recovery_steps = [
#             "manual_check",
#             "manual_retry"
#         ]

#         recovery_success = round(
#             random.uniform(
#                 0.40,
#                 0.70
#             ),
#             2
#         )

#         recovery_duration = random.randint(
#             120,
#             400
#         )

#         employee_hourly_rate = random.choice(
#             [25, 35, 50, 75]
#         )        

#     logs.append({

#         "workflow_id":
#             f"wf_{i}",

#         "industry":
#             industry,

#         "workflow_pattern":
#             workflow_pattern,

#         "failure_type":
#             failure_type,

#         "recovery_steps":
#             recovery_steps,

#         "recovery_success":
#             recovery_success,

#         "recovery_duration":
#             recovery_duration,

#         "employee_hourly_rate":
#             employee_hourly_rate
#     })

# with open(
#     "recovery_logs.json",
#     "w"
# ) as f:

#     json.dump(
#         logs,
#         f,
#         indent=2
#     )

# print(
#     f"Generated {len(logs)} recovery logs"
# )