from pandas import DataFrame

from scheduling_module.app.api.adapters.EmployeeSchedulingDataLoader import EmployeeSchedulingDataLoader
from scheduling_module.app.api.adapters.SIPTtoStoresIdealEmployeeNumber import SIPTtoStoresIdealEmployeeNumber
from scheduling_module.app.api.adapters.WeekScheduleCsvExporter import WeekScheduleCsvExporter
from scheduling_module.app.api.clients.SITPClient import SITPClient
from scheduling_module.scheduler.GeneticShiftScheduler import GeneticShiftScheduler


class EmployeeSchedulingService:
    @classmethod
    def plan_weekly_shifts(cls, employees_information: DataFrame, year: int, week: int):
        employees_scheduling_data = (
            EmployeeSchedulingDataLoader.load_file_data_into_employees_schedule(employees_information)
        )

        sitp_response = SITPClient.get_week_prediction(year, week)

        ideal_employee_number_by_store_slot = (
            SIPTtoStoresIdealEmployeeNumber.convert_sitp_to_ideal_employee_number(sitp_response)
        )

        solution = (
            GeneticShiftScheduler.generate_schedule(employees_scheduling_data, ideal_employee_number_by_store_slot)
        )

        WeekScheduleCsvExporter.produce_employees_schedule_file('','t.csv', solution,'')
