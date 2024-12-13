from scheduling_module.domain import StoresIdealEmployeeNumber
from scheduling_module.domain.EmployeeSchedule import EmployeeSchedule


class SolutionEvaluator:
    # Any solution that does not respect all the hard restrictions will be evaluated with a score of 0.
    INVALID_SOLUTION_SCORE = 0.0

    # The number of days in a week.
    WEEK_SIZE = 7

    # Number of slots in a day.
    SLOTS_IN_DAY = 4

    # The maximum number of slots that can be assigned to an employee in a day
    EMPLOYEE_SLOTS_PER_DAY = 2

    @classmethod
    def evaluate_fitness(
            cls,
            solution: list[EmployeeSchedule],
            stores_ideal_employee_number: StoresIdealEmployeeNumber,
    ) -> float:
        """
        Evaluate the fitness of a solution, according to the hard and soft restrictions.

        :param:
            solution (list): The solution to evaluate.
            stores_ideal_employee_number (StoresIdealEmployeeNumber): The ideal number of employees by store and slot.

        :return:
            float: The fitness score of the solution.
        """

        if not cls.all_slots_filled(solution):
            return cls.INVALID_SOLUTION_SCORE

        for employee in solution:
            if not cls.valid_employee_schedule(employee):
                return cls.INVALID_SOLUTION_SCORE

        return 0.0

    @classmethod
    def valid_employee_schedule(cls, employee: EmployeeSchedule) -> bool:
        return (
                cls.single_store_per_day(employee)
                and cls.valid_slots_assignment(employee)
                and employee.has_enough_week_shifts()
                and cls.validate_assigned_stores(employee)
        )

    @classmethod
    def single_store_per_day(cls, employee: EmployeeSchedule) -> bool:
        for weekday in range(cls.WEEK_SIZE):
            if len(employee.stores_by_day(weekday)) > 1:
                return False

        return True

    @classmethod
    def valid_slots_assignment(cls, employee: EmployeeSchedule) -> bool:
        for weekday in range(cls.WEEK_SIZE):
            slots_by_day = employee.slots_by_day(weekday)

            if (len(slots_by_day) > 2) or (any(slot in employee.slot_restrictions for slot in slots_by_day)):
                return False

        return True

    @classmethod
    def validate_assigned_stores(cls, employee: EmployeeSchedule) -> bool:
        assigned_store_ids = set()

        for weekday in range(cls.WEEK_SIZE):
            assigned_store_ids.update(employee.stores_by_day(weekday))

        return assigned_store_ids == employee.store_ids

    @classmethod
    def all_slots_filled(cls, solution: list[EmployeeSchedule]):
        store_ids = {store_id for employee in solution for store_id in employee.store_ids}

        expected_filled_slots_number = len(store_ids) * cls.SLOTS_IN_DAY * cls.WEEK_SIZE

        filled_slots = {shift for employee in solution for shift in employee.schedule.keys()}

        return expected_filled_slots_number == len(filled_slots)
