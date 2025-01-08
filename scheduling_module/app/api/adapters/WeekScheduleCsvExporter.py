import pandas as pd
from datetime import datetime, timedelta

from scheduling_module import Utils
from scheduling_module.domain.EmployeeSchedule import EmployeeSchedule


class WeekScheduleCsvExporter:
    @staticmethod
    def produce_employees_schedule_file(solution: list[EmployeeSchedule],
                                        year: int, week : int) -> tuple[str, pd.DataFrame]:
        """
        The resulting solution will be converted into a file.
        :param solution: The solution containing the data with which the file will be produced with.
        :param year: The year that the file will be produced.
        :param week: The week that the file will be produced.
        :return: The resulting file with employees schedule.
        """
        begin_date = Utils.get_week_first_day(year, week)

        schedule_map = WeekScheduleCsvExporter.schedule_map(solution, begin_date)

        file_name = WeekScheduleCsvExporter.assemble_file_name(year, week)

        data = []
        for (store_id, day, slot), employee_ids in sorted(schedule_map.items()):
            data.append([store_id, day, slot, ','.join(map(str, employee_ids))])

        df = pd.DataFrame(data, columns=['store_id', 'day', 'slot', 'employee_ids'])

        return file_name, df

    @staticmethod
    def schedule_map(solution: list[EmployeeSchedule], begin_date : datetime):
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

    @staticmethod
    def assemble_file_name(year: int, week : int):
        return f'{year}-week-{week}-schedule.csv'
