from scheduling_module.scheduler.models.employee_report_information import EmployeeReportInformation


class AdvancedReportInfo:
    def __init__(self):
        self.information_by_employee: dict[int, EmployeeReportInformation] = {}
