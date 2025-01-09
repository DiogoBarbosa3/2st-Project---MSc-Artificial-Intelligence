from typing import List

from scheduling_module import Utils
from scheduling_module.domain.Configuration import Configuration
from scheduling_module.domain.EmployeeSchedule import EmployeeSchedule


class SolutionValidator:
    @staticmethod
    def hard_constraints_respected(solution: List[EmployeeSchedule]) -> bool:
        """
        Ensure that all hard constraints are respected.
        :param solution: The solution to verify.
        :return: A boolean indicating whether all hard constraints are respected.
        """
        filled_store_slots = set()

        for employee in solution:
            if not SolutionValidator.validate_employee_constraints(employee, filled_store_slots):
                return False

        return SolutionValidator.validate_global_constraints(filled_store_slots, solution)

    @staticmethod
    def validate_employee_constraints(employee: EmployeeSchedule, filled_store_slots: set) -> bool:
        if not employee.has_correct_number_shifts():
            return False

        shifts_count_by_weekday = {}
        stores_by_weekday = {}
        assigned_stores = set()

        for shift, store_id in employee.schedule.items():
            if not employee.valid_slot_assignment(shift):
                return False

            filled_store_slots.add(f'{store_id}-{shift}')
            SolutionValidator.update_count_by_weekday(shifts_count_by_weekday, shift)
            SolutionValidator.update_stores_by_weekday(stores_by_weekday, shift, store_id)
            assigned_stores.add(store_id)

        if SolutionValidator.has_exceeded_limits(shifts_count_by_weekday, Configuration.MAX_SHIFTS_PER_DAY):
            return False

        if SolutionValidator.has_exceeded_stores_by_day_limits(stores_by_weekday, Configuration.MAX_STORES_PER_DAY):
            return False

        if SolutionValidator.has_exceeded_weekly_working_days(shifts_count_by_weekday):
            return False

        if not assigned_stores.issubset(set(employee.store_ids)):
            return False

        return True

    @staticmethod
    def validate_global_constraints(filled_store_slots: set, solution: List[EmployeeSchedule]) -> bool:
        stores = set()

        for employee in solution:
            stores.update(set(employee.store_ids))

        return len(filled_store_slots) == len(stores) * Configuration.WEEK_SIZE * Configuration.SLOTS_IN_DAY

    @staticmethod
    def update_count_by_weekday(count_by_weekday: dict[int, int], shift: str):
        weekday = Utils.get_week_day_from_shift(shift)
        count_by_weekday[weekday] = count_by_weekday.get(weekday, 0) + 1

    @staticmethod
    def has_exceeded_limits(count_by_weekday: dict[int, int], limit: int) -> bool:
        return any(count > limit for count in count_by_weekday.values())

    @staticmethod
    def update_stores_by_weekday(stores_by_weekday: dict[int, set[str]], shift: str, store_id: str):
        weekday = Utils.get_week_day_from_shift(shift)

        if weekday not in stores_by_weekday:
            stores_by_weekday[weekday] = {store_id}
        else:
            stores_by_weekday[weekday].add(store_id)

    @staticmethod
    def has_exceeded_stores_by_day_limits(stores_by_weekday: dict[int, set[str]], limit: int) -> bool:
        return any(len(stores) > limit for stores in stores_by_weekday.values())

    @classmethod
    def has_exceeded_weekly_working_days(cls, shifts_count_by_weekday):
        return len(shifts_count_by_weekday) > Configuration.MAXIMUM_WORK_DAYS_PER_WEEK
