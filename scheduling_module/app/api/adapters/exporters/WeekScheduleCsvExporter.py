import pandas as pd

from scheduling_module.app.api.models.WeekScheduleResponse import WeekScheduleResponse


class WeekScheduleCsvExporter:
    @staticmethod
    def produce_employees_schedule_response(schedule: WeekScheduleResponse):
        """
        The resulting solution will be converted into the content of a csv file.
        :param schedule: The solution to produce the file data with.
        :return: The resulting content of a csv file.
        """
        data = [
            {
                "store_id": store.store_id,
                "day": day.day,
                "slot": slot.slot,
                "employee_ids": ','.join(map(str, slot.employees_id)),
            }
            for store in schedule.schedules
            for day in store.days
            for slot in day.slots
        ]

        df = pd.DataFrame(data, columns=['store_id', 'day', 'slot', 'employee_ids'])

        return df
