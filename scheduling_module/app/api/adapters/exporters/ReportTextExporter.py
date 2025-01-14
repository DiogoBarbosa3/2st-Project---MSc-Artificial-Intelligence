from scheduling_module.domain.services.ReportGenerator import ReportGenerator


class ReportTextExporter:

    @staticmethod
    def export_report_text(year: int, week: int, report_type: str) -> str:
        """
        Export the report text.
        :param year: The year of the report.
        :param week: The week of the report.
        :param report_type: The type of the report.
        :return: The content of the report.
        """
        return ReportGenerator.fetch_report_content(year, week, report_type)
