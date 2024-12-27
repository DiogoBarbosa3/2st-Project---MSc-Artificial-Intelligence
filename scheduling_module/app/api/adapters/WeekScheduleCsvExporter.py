import csv
import io

import datetime

from scheduling_module.domain.EmployeeSchedule import EmployeeSchedule


class WeekScheduleCsvExporter:
    @classmethod
    def produce_employees_schedule_file(cls, solution: list[EmployeeSchedule], begin_date : datetime) -> str:
        """
        The resulting solution will be converted into a file.
        :param solution: The solution containing the data with which the file will be produced with.
        :param begin_date: The beginning date of the schedule.
        :return: The resulting file with employees schedule.
        """
        output = io.StringIO()
        writer = csv.writer(output)

        writer.writerow(['Employee', 'Day', 'Start Time', 'End Time'])

        for schedule in solution:
            writer.writerow([schedule.employee, schedule.day, schedule.start_time, schedule.end_time])

        # Return the content of the CSV file as a string
        return output.getvalue()

    @classmethod
    def employees_by_store_slot(cls, solution: list[EmployeeSchedule]) -> dict[str, list[str]]:
        employees_by_store_slot = {}

        for employee in solution:
            for shift, store_id in employee.get_schedule():
                key = f"{store_id}-{shift}"

                if key not in employees_by_store_slot:
                    employees_by_store_slot[key] = []

                employees_by_store_slot[key].append(employee.employee_id)

        return employees_by_store_slot
