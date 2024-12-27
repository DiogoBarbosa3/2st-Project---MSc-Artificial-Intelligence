from pandas import DataFrame, read_csv
import math

from scheduling_module.domain.Configuration import Configuration
from scheduling_module.domain.EmployeeSchedule import EmployeeSchedule


class EmployeeSchedulingDataLoader:
    @classmethod
    def load_file_data_into_employees_schedule(cls, file_data: DataFrame) -> list[EmployeeSchedule]:
        """
        Adapt the file data into the list of employees' schedule.
        :param:
            file_data: The file data that will be used to fill employees' preferences and restrictions.

        :return:
            list[EmployeeSchedule]: The employees to generate the schedules for.
        """
        if not cls.all_columns_in_data_frame(file_data):
            raise ValueError('The file data does not contain all required columns.')

        employee_schedules = []

        for index, row_content in file_data.iterrows():
            employee_id = row_content['employee_id']
            weekly_hours = row_content['weekly_hours']
            main_store = row_content['main_store']
            store_ids = cls.employee_store_ids(row_content['store_ids'])
            slot_preferences = cls.employee_slot_conditions(row_content['slot_preferences'])
            slot_restrictions = cls.employee_slot_conditions(row_content['slot_restrictions'])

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

    @classmethod
    def all_columns_in_data_frame(cls, file_data: DataFrame) -> bool:
        return ('employee_id' in file_data.columns and 'weekly_hours' in file_data.columns
                and 'main_store' in file_data.columns and 'store_ids' in file_data.columns
                and 'slot_preferences' in file_data.columns and 'slot_restrictions' in file_data.columns)

    @classmethod
    def employee_store_ids(cls, store_ids: str) -> list[str]:
        return store_ids.strip().split(',')

    @classmethod
    def employee_slot_conditions(cls, slot_conditions: str) -> list[str]:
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
