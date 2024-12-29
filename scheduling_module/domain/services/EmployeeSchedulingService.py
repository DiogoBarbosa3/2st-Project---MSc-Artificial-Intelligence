from pandas import DataFrame

from scheduling_module import Utils
from scheduling_module.app.api.adapters.EmployeeSchedulingDataLoader import EmployeeSchedulingDataLoader
from scheduling_module.app.api.adapters.SIPTtoStoresIdealEmployeeNumber import SIPTtoStoresIdealEmployeeNumber
from scheduling_module.app.api.adapters.WeekScheduleCsvExporter import WeekScheduleCsvExporter
from scheduling_module.app.api.clients.SITPClient import SITPClient
from scheduling_module.scheduler.GeneticShiftScheduler import GeneticShiftScheduler


class EmployeeSchedulingService:
    @classmethod
    def plan_weekly_shifts(cls, employees_information: DataFrame, year: int, week: int):
        """
        Plans the weekly shifts for employees based on the SITP prediction and employee availability.

        This method is responsible for:
        1. Loading employee data.
        2. Fetching the weekly SITP (Store Ideal Time Prediction) data.
        3. Converting the SITP data into ideal employee numbers by store and time slot.
        4. Generating an optimal employee schedule using a genetic algorithm.
        5. Exporting the generated schedule to a CSV file for further processing.

        :param employees_information: A DataFrame containing employee information including availability,
                                      preferences, and any relevant data required for shift planning.
        :param year: The year for which the weekly schedule is to be planned.
        :param week: The week of the year (1-52/53) for which the schedule is to be planned.

        :return: None. The method generates and exports a schedule for the given week and year.
        """
        employees_scheduling_data = (
            EmployeeSchedulingDataLoader.load_file_data_into_employees_schedule(employees_information)
        )

        sitp_response = SITPClient.get_week_prediction(year, week)

        ideal_employee_number_by_store_slot = (
            SIPTtoStoresIdealEmployeeNumber.convert_sitp_to_ideal_employee_number(sitp_response)
        )

        genetic = GeneticShiftScheduler()

        solution = (
            genetic.generate_schedule(employees_scheduling_data, ideal_employee_number_by_store_slot)
        )

        begin_date = Utils.get_week_first_day(year, week)

        WeekScheduleCsvExporter.produce_employees_schedule_file('TODO','TODO.csv', solution, begin_date)
