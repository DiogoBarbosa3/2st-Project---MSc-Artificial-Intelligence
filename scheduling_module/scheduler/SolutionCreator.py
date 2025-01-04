import random
from typing import List
from scheduling_module.Utils import get_week_day_from_shift
from scheduling_module.domain.EmployeeSchedule import EmployeeSchedule


class SolutionCreator:

    @staticmethod
    def create_solution(employees_scheduling_data: List[EmployeeSchedule]) -> List[EmployeeSchedule]:
        """
        Create a possible solution for the scheduling problem.
        A solution is a list of employees where each employee has a schedule assigned.

        :param employees_scheduling_data: List of EmployeeSchedule objects.
        :return: List of EmployeeSchedule objects with schedules assigned.
        """
        # Make a copy of the employees to avoid modifying the original list
        employees_scheduling_data_cp = [employee.__copy__() for employee in employees_scheduling_data]

        store_based_pre_solution = SolutionCreator.store_based_scheduling(employees_scheduling_data_cp)

        # Complete the schedule for each employee
        solution = SolutionCreator.employee_based_scheduling(store_based_pre_solution)

        return solution

    @staticmethod
    def store_based_scheduling(employees_scheduling_data: list[EmployeeSchedule]) -> list[EmployeeSchedule]:
        """
        Ensure that all stores have full shift coverage by assigning employees to uncovered shifts.

        :param employees_scheduling_data: List of employees to schedule.
        :return: List of employees with store-based schedules assigned.
        """
        store_ids = SolutionCreator.get_all_stores(employees_scheduling_data)

        store_coverage = {store_id: {f"{day}-{slot}": 0
                                     for day in range(7)
                                     for slot in range(4)}
                          for store_id in store_ids}

        uncovered_shifts = SolutionCreator.create_uncovered_shifts(store_ids)
        while uncovered_shifts:
            # Sort uncovered shifts by store coverage (most uncovered first)
            uncovered_shifts.sort(key=lambda x: store_coverage[x[0]][x[1]])

            store_id, slot = uncovered_shifts.pop(0)
            available_employee = SolutionCreator.find_available_employee(employees_scheduling_data, store_id, slot)

            if available_employee:
                available_employee.add_shift(slot, store_id)
                store_coverage[store_id][slot] = 1
            else:
                print(f"No available employee for store {store_id} and slot {slot}")

        return employees_scheduling_data

    @staticmethod
    def employee_based_scheduling(employees_scheduling_data) -> list[EmployeeSchedule]:
        [SolutionCreator.complete_employee_schedule(employee)
         for employee in employees_scheduling_data if
         not employee.has_correct_number_shifts()]

        return employees_scheduling_data

    @staticmethod
    def get_all_stores(employees_scheduling_data: list[EmployeeSchedule]) -> set[str]:
        return set([store_id
                    for employee in employees_scheduling_data
                    for store_id in employee.store_ids])

    @staticmethod
    def create_uncovered_shifts(store_ids: set[str]) -> list[tuple[str, str]]:
        return [(store_id, f"{day}-{slot}")
                for store_id in store_ids
                for day in range(7)
                for slot in range(4)]

    @staticmethod
    def find_available_employee(employees_scheduling_data: list[EmployeeSchedule], store_id: str,
                                slot: str) -> EmployeeSchedule:
        candidates = [employee
                      for employee in employees_scheduling_data
                      if employee.can_cover_shift(store_id, slot)]
        # Sort by number of stores the employee can work at, then by number of shifts already assigned
        candidates.sort(key=lambda x: (len(x.store_ids), len(x.schedule)))
        return candidates[0] if candidates else None

    @staticmethod
    def complete_employee_schedule(employee: EmployeeSchedule):
        """
        Complete the schedule for an employee by assigning shifts until the weekly hours are reached.
        The shifts are assigned randomly and the store is either the already assigned for that day or a random from
        the employee's store list.

        :param employee: the employee to complete the schedule for.
        """
        num_shifts_left = employee.get_num_shifts_to_assign()
        assignable_slots = employee.get_assignable_slots()

        while num_shifts_left > 0:
            slot = random.choice(assignable_slots)
            assignable_slots.remove(slot)

            store_id = SolutionCreator.get_already_assigned_or_random_store(employee, slot)

            was_shift_added = employee.add_shift(slot, store_id)

            if was_shift_added:
                assignable_slots = SolutionCreator.recalculate_assignable_slots(assignable_slots, employee, slot)
                num_shifts_left -= 1

    @staticmethod
    def get_already_assigned_or_random_store(employee: EmployeeSchedule, slot: str) -> str:
        weekday = get_week_day_from_shift(slot)
        return employee.get_store_of_the_day_or_none(weekday) or random.choice(employee.store_ids)

    @staticmethod
    def recalculate_assignable_slots(assignable_slots: list[str], employee: EmployeeSchedule, slot: str):
        if employee.has_max_number_of_shifts_per_day_assigned(get_week_day_from_shift(slot)):
            assignable_slots = [s for s in assignable_slots
                                if get_week_day_from_shift(s) != get_week_day_from_shift(slot)]

        if employee.has_max_occupied_days_in_week():
            assignable_slots = [s for s in assignable_slots if get_week_day_from_shift(s) in employee.occupied_days]

        return assignable_slots
