from pandas import DataFrame
import math

from scheduling_module import Utils
from scheduling_module.domain.Configuration import Configuration
from scheduling_module.domain.EmployeeSchedule import EmployeeSchedule


class EmployeeSchedulingDataLoader:
    @staticmethod
    def load_file_data_into_employees_schedule(file_data: DataFrame) -> list[EmployeeSchedule]:
        """
        Adapt the file data into the list of employees' schedule.
        :param:
            file_data: The file data that will be used to fill employees' preferences and restrictions.

        :return:
            list[EmployeeSchedule]: The employees to generate the schedules for.
        """
        EmployeeSchedulingDataLoader.all_columns_in_data_frame(file_data)

        employee_schedules = []

        for index, row_content in file_data.iterrows():
            employee_id = row_content['employee_id']
            weekly_hours = row_content['weekly_hours']
            main_store = row_content['main_store']
            store_ids = Utils.employee_store_ids(str(row_content['store_ids']))
            slot_preferences = EmployeeSchedulingDataLoader.employee_slot_conditions(row_content['slot_preferences'])
            slot_restrictions = EmployeeSchedulingDataLoader.employee_slot_conditions(row_content['slot_restrictions'])

            employee_schedule = EmployeeSchedule(
                employee_id,
                weekly_hours,
                store_ids,
                slot_restrictions,
                slot_preferences,
                main_store
            )

            employee_schedules.append(employee_schedule)

        return employee_schedules

    @staticmethod
    def all_columns_in_data_frame(file_data: DataFrame) -> None:
        missing_columns = [col for col in ['employee_id', 'weekly_hours', 'main_store', 'store_ids', 'slot_preferences',
                                           'slot_restrictions'] if col not in file_data.columns]
        if missing_columns:
            raise ValueError(f"The file data is missing the following columns: {', '.join(missing_columns)}.")

    @staticmethod
    def employee_slot_conditions(slot_conditions: str) -> list[str]:
        if not slot_conditions or (isinstance(slot_conditions, str) and slot_conditions.strip() == ""):
            return []

        if isinstance(slot_conditions, float) and math.isnan(slot_conditions):
            return []

        conditions = slot_conditions.strip().split(',')

        result = []

        for condition in conditions:
            if '-' in condition:
                result.append(condition)
            else:
                for slot in range(Configuration.SLOTS_IN_DAY):
                    result.append(f'{condition}-{slot}')

        return result
