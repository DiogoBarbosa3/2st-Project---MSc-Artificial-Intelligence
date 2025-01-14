from scheduling_module.scheduler.models.advanced_report_info import EmployeeReportInformation
from scheduling_module.scheduler.models.store_report_information import StoreReportInformation


class SimpleReportInfo:
    def __init__(self):
        self.employee_information: EmployeeReportInformation = EmployeeReportInformation()
        self.store_information: StoreReportInformation = StoreReportInformation()
