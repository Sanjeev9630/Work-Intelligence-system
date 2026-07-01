from pathlib import Path

from jinja2 import (
    Environment,
    FileSystemLoader,
    select_autoescape,
)


class HTMLReportGenerator:

    def generate(

        self,

        company,

        industry,

        workflow,

        recovery,

        business,

        human_roi,

        blueprint,

        comparison,

        industry_summary,

        output_file=None

    ):

        base_dir = Path(__file__).parent

        templates_dir = (
            base_dir / "templates"
        )

        reports_dir = (
            Path.cwd() / "reports"
        )

        reports_dir.mkdir(
            exist_ok=True
        )

        env = Environment(

            loader=FileSystemLoader(
                templates_dir
            ),

            autoescape=select_autoescape(
                ["html", "xml"]
            )

        )

        template = env.get_template(
            "report.html"
        )

        html = template.render(

            company=company,

            industry=industry,

            workflow=workflow,

            recovery=recovery,

            business=business,

            human_roi=human_roi,

            blueprint=blueprint,

            comparison=comparison,

            industry_summary=industry_summary

        )

        if output_file is None:

            filename = (
                f"{industry.lower()}_report.html"
            )

            output_file = (
                reports_dir / filename
            )

        else:

            output_file = Path(output_file)

        with open(

            output_file,

            "w",

            encoding="utf-8"

        ) as f:

            f.write(html)

        print()

        print(
            "=" * 60
        )

        print(
            "HTML REPORT GENERATED"
        )

        print(
            "=" * 60
        )

        print()

        print(
            output_file.resolve()
        )

        return output_file