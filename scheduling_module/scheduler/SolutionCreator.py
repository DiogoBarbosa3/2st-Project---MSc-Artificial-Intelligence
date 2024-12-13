from scheduling_module.domain.EmployeeSchedule import EmployeeSchedule
from scheduling_module.Utils import get_week_day_from_slot
import random


class SolutionCreator:

    @classmethod
    def create_solution(
        cls, employees_scheduling_data: list[EmployeeSchedule]
    ) -> list[EmployeeSchedule]:
        """
        Create a possible solution for the scheduling problem.
        A solution is a list of employees where each employee has a schedule assigned.

        :param employees_scheduling_data: List of EmployeeSchedule objects.
        :return: List of EmployeeSchedule objects with schedules assigned.
        """
        # Start by trying to achieve a minimum coverage for each store
        store_based_pre_solution = cls.store_based_scheduling(employees_scheduling_data)

        # Complete the schedule for each employee
        solution = cls.employee_based_scheduling(store_based_pre_solution)

        return solution

    @classmethod
    def store_based_scheduling(
        cls, employees_scheduling_data: list[EmployeeSchedule]
    ) -> list[EmployeeSchedule]:
        """
        Ensure that all stores have full shift coverage by assigning employees to uncovered shifts.

        :param employees_scheduling_data: List of EmployeeSchedule objects.
        :return: List of EmployeeSchedule objects with some shifts assigned.
        """
        store_ids = cls.get_all_stores(employees_scheduling_data)

        store_coverage = {
            store_id: {f"{day}-{slot}": 0 for day in range(7) for slot in range(4)}
            for store_id in store_ids
        }

        uncovered_shifts = cls.create_uncovered_shifts(store_ids)
        while uncovered_shifts:
            # Sort uncovered shifts by store coverage (most uncovered first)
            uncovered_shifts.sort(key=lambda x: store_coverage[x[0]][x[1]])

            store_id, slot = uncovered_shifts.pop(0)
            available_employee = cls.find_available_employee(
                employees_scheduling_data, store_id, slot
            )

            if available_employee:
                available_employee.add_shift(slot, store_id)
                store_coverage[store_id][slot] = 1
            else:
                print(f"No available employee for store {store_id} and slot {slot}")

        return employees_scheduling_data

    @classmethod
    def employee_based_scheduling(
        cls, employees_scheduling_data
    ) -> list[EmployeeSchedule]:
        for employee in employees_scheduling_data:
            if not employee.has_enough_week_shifts():
                cls.complete_employee_schedule(employee)
        return employees_scheduling_data

    @classmethod
    def get_all_stores(
        cls, employees_scheduling_data: list[EmployeeSchedule]
    ) -> set[str]:
        return set(
            [
                store_id
                for employee in employees_scheduling_data
                for store_id in employee.store_ids
            ]
        )

    @classmethod
    def create_uncovered_shifts(cls, store_ids: set[str]) -> list[tuple[str, str]]:
        return [
            (store_id, f"{day}-{slot}")
            for store_id in store_ids
            for day in range(7)
            for slot in range(4)
        ]

    @classmethod
    def find_available_employee(
        cls, employees_scheduling_data: list[EmployeeSchedule], store_id: str, slot: str
    ) -> EmployeeSchedule:
        candidates = [
            employee
            for employee in employees_scheduling_data
            if employee.can_cover_shift(store_id, slot)
        ]
        # Sort by number of stores the employee can work at, then by number of shifts already assigned
        candidates.sort(key=lambda x: (len(x.store_ids), len(x.schedule)))
        return candidates[0] if candidates else None

    @classmethod
    def complete_employee_schedule(cls, employee: EmployeeSchedule):
        num_shifts_left = employee.get_num_shifts_to_assign()
        assignable_slots = employee.get_assignable_slots()

        while num_shifts_left > 0:
            slot = random.choice(assignable_slots)
            assignable_slots.remove(slot)
            store_id = cls.get_already_assigned_or_random_store(employee, slot)
            employee.add_shift(slot, store_id)

            num_shifts_left -= 1

    @classmethod
    def get_already_assigned_or_random_store(
        cls, employee: EmployeeSchedule, slot: str
    ) -> str:
        """
        If the employee already has a store assigned on that day, return that store.
        Otherwise, return a random store.
        :return: The store_id
        """
        weekday = get_week_day_from_slot(slot)
        return employee.get_store_of_the_day_or_none(weekday) or random.choice(
            employee.store_ids
        )
