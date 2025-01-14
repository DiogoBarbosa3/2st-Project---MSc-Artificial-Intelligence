from pandas import DataFrame

from scheduling_module.app.api.adapters.exporters.WeekScheduleJSONExporter import WeekScheduleJSONExporter
from scheduling_module.app.api.adapters.loaders.EmployeeSchedulingDataLoader import EmployeeSchedulingDataLoader
from scheduling_module.app.api.adapters.SIPTtoStoresIdealEmployeeNumber import SIPTtoStoresIdealEmployeeNumber
from scheduling_module.app.api.adapters.loaders.StoresDataLoader import StoresDataLoader
from scheduling_module.app.api.clients.SITPClient import SITPClient
from scheduling_module.app.api.models.WeekScheduleResponse import WeekScheduleResponse
from scheduling_module.domain.EmployeeSchedule import EmployeeSchedule
from scheduling_module.domain.StoresIdealEmployeeNumber import StoresIdealEmployeeNumber
from scheduling_module.domain.services.ReportGenerator import ReportGenerator
from scheduling_module.scheduler.genetic_algorithm.GeneticShiftScheduler import GeneticShiftScheduler


class EmployeeSchedulingService:
    @staticmethod
    def plan_weekly_shifts(employees_information: DataFrame, year: int, week: int) -> WeekScheduleResponse:
        """
        Plans the weekly shifts for employees based on the SITP prediction and employee availability.

        This method is responsible for:
        1. Loading employee data.
        2. Fetching the weekly SITP (Store Ideal Time Prediction) data.
        3. Converting the SITP data into ideal employee numbers by store and time slot.
        4. Generating an optimal employee schedule using a genetic algorithm.
        5. Exporting the generated schedule into a JSON.

        :param employees_information: A DataFrame containing employee information including availability,
                                      preferences, and any relevant data required for shift planning.
        :param year: The year for which the weekly schedule is to be planned.
        :param week: The week of the year (1-52/53) for which the schedule is to be planned.

        :return: tuple[str, WeekScheduleResponse]. The file's content.
        """
        employees_scheduling_data = (
            EmployeeSchedulingDataLoader.load_file_data_into_employees_schedule(employees_information)
        )

        ideal_employee_number_by_store_slot = (
            EmployeeSchedulingService.determine_ideal_employee_number(year, week, employees_information)
        )

        solution = (
            EmployeeSchedulingService.generate_schedule(employees_scheduling_data, ideal_employee_number_by_store_slot)
        )

        solution_fitness = ReportGenerator.generate_reports(solution, ideal_employee_number_by_store_slot, year, week)

        file_content = (
            WeekScheduleJSONExporter.produce_employees_schedule_response(solution, solution_fitness, year, week)
        )

        return file_content

    @staticmethod
    def determine_ideal_employee_number(year: int, week: int, employees_information: DataFrame):
        stores_id = StoresDataLoader.load_file_data_into_stores(employees_information)

        sitp_response = SITPClient.get_week_prediction(year, week, stores_id)

        return SIPTtoStoresIdealEmployeeNumber.convert_sitp_to_ideal_employee_number(sitp_response)

    @staticmethod
    def generate_schedule(employees_scheduling_data: list[EmployeeSchedule],
                          ideal_employee_number_by_store_slot: StoresIdealEmployeeNumber):
        genetic = GeneticShiftScheduler()

        return genetic.generate_schedule(employees_scheduling_data, ideal_employee_number_by_store_slot)
