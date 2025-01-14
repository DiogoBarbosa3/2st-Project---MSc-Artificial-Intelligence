import os

from scheduling_module.domain.EmployeeSchedule import EmployeeSchedule
from scheduling_module.domain.StoresIdealEmployeeNumber import StoresIdealEmployeeNumber
from scheduling_module.scheduler.SolutionEvaluator import SolutionEvaluator
from scheduling_module.scheduler.models.advanced_report_info import AdvancedReportInfo
from scheduling_module.scheduler.models.simple_report_info import SimpleReportInfo


class ReportGenerator:
    @staticmethod
    def generate_reports(solution: list[EmployeeSchedule],
                         ideal_employee_number_by_store_slot: StoresIdealEmployeeNumber,
                         year: int, week: int) -> float:
        evaluator = SolutionEvaluator()

        solution_fitness = evaluator.evaluate_fitness(solution, ideal_employee_number_by_store_slot)

        simple_report_info = evaluator.simple_report_info
        advanced_report_info = evaluator.advanced_report_info

        current_dir = os.path.dirname(os.path.abspath(__file__))
        reports_folder = os.path.join(current_dir, '..', '..', 'reports')
        os.makedirs(reports_folder, exist_ok=True)

        simple_file_name = os.path.join(reports_folder, f'{year}-week-{week}-simple-report.txt')
        advanced_file_name = os.path.join(reports_folder, f'{year}-week-{week}-employees-report.txt')

        ReportGenerator.generate_simple_report(simple_report_info, solution_fitness[0], simple_file_name)
        ReportGenerator.generate_employees_report(advanced_report_info, solution_fitness[0], advanced_file_name)

        return solution_fitness[0]

    @staticmethod
    def generate_simple_report(simple_report_info: SimpleReportInfo,
                               solution_fitness: float,
                               file_name: str) -> None:
        store_info = simple_report_info.store_information
        employee_info = simple_report_info.employee_information

        with open(file_name, 'w') as file:
            file.write(f"The solution's fitness score is {solution_fitness:.2f} out of 100.\n\n")

            file.write(
                f"Store slots overfitting: {store_info.store_slots_overfitting}/{store_info.store_slots_total}\n")
            file.write(
                f"Store slots underfitting: {store_info.store_slots_underfitting}/{store_info.store_slots_total}\n\n")

            file.write(
                f"Main store unattended: {employee_info.main_store_unattended}/{employee_info.main_store_total}\n")
            file.write(
                f"Slot preferences unattended: {employee_info.slot_preferences_unattended}/{employee_info.slot_preferences_total}\n")

            file.write(
                f"Number of non consecutive slots for employees: {len(employee_info.non_consecutive_shifts)}\n")

    @staticmethod
    def generate_employees_report(advanced_report_info: AdvancedReportInfo,
                                  solution_fitness: float,
                                  file_name: str) -> None:
        information_by_employee = advanced_report_info.information_by_employee

        with open(file_name, 'w') as file:
            file.write(f"The solution's fitness score is {solution_fitness:.2f} out of 100.\n\n")

            file.write("Detailed Employee Information:\n")
            for idx, (employee_id, report_info) in enumerate(information_by_employee.items()):
                file.write(f"Employee ID: {employee_id}\n")
                file.write(
                    f"Main store unattended: {report_info.main_store_unattended}/{report_info.main_store_total}\n")
                file.write(
                    f"Slot preferences unattended: {report_info.slot_preferences_unattended}/{report_info.slot_preferences_total}\n")
                file.write(
                    f"Non consecutive shifts: {report_info.non_consecutive_shifts}\n")
                if idx < len(information_by_employee) - 1:
                    file.write("\n")

    @staticmethod
    def fetch_report_content(year: int, week: int, report_type: str) -> str:
        """
        Fetch the content of the simple report.
        :param year: The year of the report.
        :param week: The week of the report.
        :param report_type: The type of the report.
        :return: The content of the simple report.
        """
        file_name = f'{year}-week-{week}-{report_type}-report.txt'

        current_dir = os.path.dirname(os.path.abspath(__file__))
        reports_folder = os.path.join(current_dir, '..', '..', 'reports')
        file_path = os.path.join(reports_folder, file_name)

        try:
            with open(file_path, 'r') as file:
                return file.read()
        except FileNotFoundError:
            print(f'The file {file_name} does not exist.')
            raise FileNotFoundError(f'The file {file_name} does not exist.')
