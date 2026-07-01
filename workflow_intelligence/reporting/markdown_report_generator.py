from pathlib import Path

class MarkdownReportGenerator:


    def generate(

        self,

        industry,

        workflow_result,

        recovery_result,

        industry_summary

    ):

        Path("reports").mkdir(
            exist_ok=True
        )

        report = f"""


        # WORKFLOW ANALYSIS REPORT

        ## Industry

        {industry.title()}

        ---

        ## WORK MEASUREMENT

        Monthly Capacity Loss:
        {industry_summary['total_capacity_hours']} hrs

        Capacity Cost:
        ${industry_summary['total_capacity_cost']}

        ---

        ## WORKFLOW INTELLIGENCE

        Workflow:

        {' → '.join(workflow_result['top']['pattern'])}

        Frequency:
        {workflow_result['top']['frequency']}

        Current Success:
        {round(workflow_result['top']['avg_success']*100,2)}%

        Recommended Workflow:

        {' → '.join(workflow_result['transformed'])}

        Predicted Success:
        {workflow_result['prediction']['predicted_success']}%

        Predicted Duration:
        {workflow_result['prediction']['predicted_duration']} sec

        ---

        ## HUMAN RECOVERY INTELLIGENCE

        Failure:
        {recovery_result['strategy']['failure']}

        Recovery Strategy:

        {' → '.join(
        recovery_result['strategy']['strategy']
        )}

        Recovery Success:
        {round(recovery_result['strategy']['avg_success']*100,2)}%

        Auto-Heal Savings:
        ${recovery_result['roi']['cost_saved']}

        ---

        ## RECOMMENDED AGENT

        Agent:
        {workflow_result['agent_name']}

        Monthly Savings:
        ${workflow_result['roi_metrics']['cost_saved']}

        ROI:
        {workflow_result['roi_metrics']['roi']}%

        ---

        ## FINAL RECOMMENDATION

        Build:

        {workflow_result['agent_name']}

        Expected Impact:

        • Reduced capacity loss

        • Improved workflow success

        • Automated repetitive work

        • Reduced recovery effort

        • Positive ROI
        """


        filename = (
            f"reports/"
            f"{industry}_report.md"
        )

        with open(
            filename,
            "w",
            encoding="utf-8"
        ) as f:

            f.write(report)

        print(
            f"\nReport generated: "
            f"{filename}"
        )

