import csv
from io import StringIO
from datetime import datetime, timedelta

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
        output = StringIO()
        writer = csv.writer(output, delimiter=';')

        writer.writerow(['store_id', 'day', 'slot', 'employee_ids'])

        # Organize data
        schedule_map = cls.schedule_map(solution, begin_date)

        for (store_id, day, slot), employee_ids in sorted(schedule_map.items()):
            writer.writerow([store_id, day, slot, ','.join(map(str, employee_ids))])

        return output.getvalue()

    @classmethod
    def schedule_map(cls, solution: list[EmployeeSchedule], begin_date : datetime):
        schedule_map = {}
        for employee in solution:
            for time_slot, store_id in employee.schedule.items():
                weekday, slot = map(int, time_slot.split('-'))
                day = (begin_date + timedelta(days=weekday)).strftime('%Y-%m-%d')
                key = (store_id, day, slot)
                if key not in schedule_map:
                    schedule_map[key] = []
                schedule_map[key].append(employee.employee_id)

        return schedule_map
