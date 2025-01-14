from datetime import datetime, timedelta

from scheduling_module import Utils
from scheduling_module.app.api.models.WeekScheduleResponse import WeekScheduleResponse, ScheduleBySlot, ScheduleByDay, \
    ScheduleByStore
from scheduling_module.domain.EmployeeSchedule import EmployeeSchedule


class WeekScheduleJSONExporter:
    @staticmethod
    def produce_employees_schedule_response(solution: list[EmployeeSchedule], solution_fitness: float,
                                            year: int, week : int) -> WeekScheduleResponse:
        """
        The resulting solution will be converted into a JSON response.
        :param solution: The solution containing the data with which the JSON will be produced with.
        :param solution_fitness: The fitness score of the solution.
        :param year: The year for which the schedule was produced.
        :param week: The week for which the schedule was produced.
        :return: The resulting schedule in JSON format.
        """
        begin_date = Utils.get_week_first_day(year, week)

        schedule_map = WeekScheduleJSONExporter.schedule_map(solution, begin_date)

        response = WeekScheduleJSONExporter.assemble_week_schedule_response(schedule_map, solution_fitness)

        return response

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
    def assemble_week_schedule_response(schedule_map: dict, solution_fitness: float) -> WeekScheduleResponse:
        store_map = {}

        for (store_id, day, slot), employees in schedule_map.items():
            if store_id not in store_map:
                store_map[store_id] = {}
            if day not in store_map[store_id]:
                store_map[store_id][day] = []
            store_map[store_id][day].append(
                ScheduleBySlot(slot=str(slot), employees_id=sorted(map(str, employees)))
            )

        schedules = []
        for store_id, days in store_map.items():
            day_objects = [
                ScheduleByDay(
                    day=day,
                    slots=sorted(slots, key=lambda s: s.slot)
                )
                for day, slots in sorted(days.items(), key=lambda d: d[0])
            ]
            schedules.append(ScheduleByStore(store_id=store_id, days=day_objects))

        return WeekScheduleResponse(schedules=schedules, solution_fitness=solution_fitness)
