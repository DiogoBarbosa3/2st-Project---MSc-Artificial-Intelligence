import os
import csv
from datetime import datetime, timedelta

from scheduling_module.domain.EmployeeSchedule import EmployeeSchedule


class WeekScheduleCsvExporter:
    @classmethod
    def produce_employees_schedule_file(cls, output_path: str, file_name: str,
                                        solution: list[EmployeeSchedule], begin_date : datetime) -> None:
        """
        The resulting solution will be converted into a file.
        :param output_path: The path to which the file will be written.
        :param file_name: The name of the file to be written.
        :param solution: The solution containing the data with which the file will be produced with.
        :param begin_date: The beginning date of the schedule.
        :return: The resulting file with employees schedule.
        """
        schedule_map = cls.schedule_map(solution, begin_date)

        if not output_path or output_path.strip() == "":
            raise ValueError("The 'output_path' parameter is required and cannot be None or an empty string.")
        if not file_name or file_name.strip() == "":
            raise ValueError("The 'file_name' parameter is required and cannot be None or an empty string.")

        full_path = os.path.join(output_path, file_name)

        os.makedirs(output_path, exist_ok=True)

        with open(full_path, 'w', newline='') as csvfile:
            writer = csv.writer(csvfile, delimiter=';')
            writer.writerow(['store_id', 'day', 'slot', 'employee_ids'])

            for (store_id, day, slot), employee_ids in sorted(schedule_map.items()):
                writer.writerow([store_id, day, slot, ','.join(map(str, employee_ids))])

    @classmethod
    def schedule_map(cls, solution: list[EmployeeSchedule], begin_date : datetime):
        schedule_map = {}
        for employee in solution:
            for time_slot, store_id in employee.schedule.items():
                weekday, slot = map(int, time_slot.split('-'))
                day = (begin_date + timedelta(days=weekday)).strftime('%Y-%m-%d')
                key = (store_id, day, slot+1)
                if key not in schedule_map:
                    schedule_map[key] = []
                schedule_map[key].append(employee.employee_id)

        return schedule_map
