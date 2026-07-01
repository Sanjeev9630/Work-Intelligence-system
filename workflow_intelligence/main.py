

import json

from schemas.workflow import Workflow

from services.workflow_service import (
    WorkflowService
)

from measurement_intelligence.reporting.outcome_report import (
    OutcomeReport
)

from measurement_intelligence.capacity.capacity_report import (
    CapacityReport
)

from recovery_intelligence.recovery_candidate_selector import (
    RecoveryCandidateSelector
)

from measurement_intelligence.industry.industry_report import (
    IndustryReport
)

with open(
    "data/sample_workflows.json"
) as f:
    data = json.load(f)

workflows = [
    Workflow(**x)
    for x in data
]

SELECTED_INDUSTRY = "customer_support"     # "recruiting" , "finance" , "operations" , "sales" , "customer_success" , "customer_support"

result = WorkflowService().run(
    workflows,
    industry=SELECTED_INDUSTRY
)

from schemas.recovery_log import RecoveryEvent
from services.recovery_service import RecoveryService

with open(
    "data/recovery_logs.json"
) as f:
    recovery_data = json.load(f)

events = [
    RecoveryEvent(**x)
    for x in recovery_data
]


print()
print("=" * 60)
print("AUTOSTEP ANALYSIS REPORT")
print("=" * 60)

print()

print(
    f"Industry: {SELECTED_INDUSTRY}"
)

print(
    f"Workflows Analyzed: "
    f"{len(workflows)}"
)

print(
    f"Recovery Events: "
    f"{len(events)}"
)


candidate = RecoveryCandidateSelector().select(events, SELECTED_INDUSTRY)

recovery_result = RecoveryService().run(
    events,
    industry=SELECTED_INDUSTRY,
    workflow_pattern=candidate["workflow_pattern"],
    failure_type=candidate["failure_type"]
)




top = result["top"]
recommended = result["recommended"]
transformed = result["transformed"]
prediction = result["prediction"]
opportunity  = result["opportunity"]
agent_name = result["agent_name"]
customer_reach = result["customer_reach"]
estimated_savings = result["estimated_savings"]
opportunity_score = result["opportunity_score"]
blueprint = result["blueprint"]
comparison = result["comparison"]
industry_metrics = result["industry_metrics"]
industry_summary = result["industry_summary"]
current_cost = result["current_cost"]
improved_cost = result["improved_cost"]
roi_metrics = result["roi_metrics"]
leaks = result["leaks"]
capacity_cost = result["capacity_cost"]
human_roi = result["human_roi"]


print("=" * 50)

print("1. MAP HOW WORK HAPPENS")

print("=" * 50)

print("Top Repetitive Workflow:\n")
# print(f"Agent: {agent_name}")

print(
    # f"Workflow Pattern: "
    f"{'\n↓\n'.join(top['pattern'])}"
)

print()

print(
    f"Frequency: "
    f"{top['frequency']}"
)

print(
    f"Average Duration: "
    f"{round(top['avg_duration'])} sec"
)

print(
    f"Average Success: "
    f"{round(top['avg_success'] * 100, 2)}%"
)


IndustryReport().print_report(
    SELECTED_INDUSTRY,
    industry_metrics,
    industry_summary
)


CapacityReport().print_report(
    leaks,
    capacity_cost,
    human_roi
)



if recommended:
    print()
    print("=" * 50)
    print("3. FIND AUTOMATION OPPORTUNITIES")
    print("=" * 50)

    print()

    print(
        f"Automation Readiness: "
        f"{opportunity['automation_potential']}/100"
    )
    print()

    print(
        f"Current Workflow:\n"
        f"{'\n↓\n'.join(top['pattern'])}"
    )

    print()

    print(
        f"Recommended Workflow:\n"
        f"{'\n↓\n'.join(recommended["pattern"])}"
    )

    print()

    print(
        f"Expected Success: "
        f"{round(recommended['avg_success'] * 100, 2)}%"
    )

    print(
        f"Expected Duration: "
        f"{round(recommended['avg_duration'])} sec"
    )

    print("Time Saved:")


if recovery_result:
    from recovery_intelligence.reporting.recovery_report import (RecoveryReport)
    RecoveryReport().print_report(
        recovery_result["strategy"],
        recovery_result["prediction"],
        recovery_result["auto_heal"],
        recovery_result["economics"],
        recovery_result["roi"],
    )
else:
    print("No matching recovery pattern found")




print()
print("=" * 50)
print("5. RECOMMENDED AGENT")
print("=" * 50)

print()

print(
    f"Agent: "
    f"{agent_name}"
)

print()

print(json.dumps(blueprint,indent=2))

print()


OutcomeReport().generate(
    current_cost,
    improved_cost,
    roi_metrics
)


print()

print("=" * 50)
print("FINAL RECOMMENDATION")
print("=" * 50)

print()

print(
    f"Build : "
    f"{agent_name}"
)

print()

print(
    f"Monthly Savings: "
    f"${roi_metrics['cost_saved']}"
)

print(
    f"Hours Recovered: "
    f"{capacity_cost['monthly_hours_lost']} hrs"
)

print(
    f"Success Improvement: "
    f"{comparison['success_gain']}%"
)




from reporting.markdown_report_generator import (
    MarkdownReportGenerator
)

MarkdownReportGenerator().generate(
    industry=SELECTED_INDUSTRY,
    workflow_result=result,
    recovery_result=recovery_result,
    industry_summary=industry_summary
)


from reporting.html_report_generator import (
    HTMLReportGenerator
)

HTMLReportGenerator().generate(

    company=f"Acme {SELECTED_INDUSTRY}",

    industry=SELECTED_INDUSTRY,

    workflow={

        "top": top,

        "recommended": recommended,

        "transformed": transformed,

        "prediction": prediction,

        "opportunity": opportunity,

    },

    recovery={

        "strategy": recovery_result["strategy"],

        "prediction": recovery_result["prediction"],

        "economics": recovery_result["economics"],

        "roi": recovery_result["roi"],

        "auto_heal": recovery_result["auto_heal"],

    },

    business={

        "current_cost": current_cost,

        "improved_cost": improved_cost,

        "roi": roi_metrics,

    },

    human_roi=human_roi,

    blueprint=blueprint,

    comparison=comparison,

    industry_summary=industry_summary

)