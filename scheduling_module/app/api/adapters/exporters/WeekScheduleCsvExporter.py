import pandas as pd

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
        file_name = WeekScheduleCsvExporter.assemble_file_name(year, week)

        data = []
        for (store_id, day, slot), employee_ids in sorted(schedule_map.items()):
            data.append([store_id, day, slot, ','.join(map(str, employee_ids))])

        df = pd.DataFrame(data, columns=['store_id', 'day', 'slot', 'employee_ids'])

        return file_name, df

    @staticmethod
    def assemble_file_name(year: int, week : int):
        return f'{year}-week-{week}-schedule.csv'
