from scheduling_module.domain import StoresIdealEmployeeNumber
from scheduling_module.domain.EmployeeSchedule import EmployeeSchedule


class SolutionEvaluator:
    # Any solution that does not respect all the hard restrictions will be evaluated with a score of 0.
    INVALID_SOLUTION_SCORE = 0.0

    # The number of days in a week.
    WEEK_SIZE = 7

    # Number of slots in a day.
    SLOTS_IN_DAY = 4

    # The maximum number of slots that can be assigned to an employee in a day.
    EMPLOYEE_SLOTS_PER_DAY = 2

    # The bonus applied to a solution that attends employee slot preferences.
    SLOT_PREFERENCE_REWARD = 0.5

    # The bonus applied to a solution that attends employee store preferences.
    STORE_PREFERENCE_REWARD = 0.5

    # The solution elements don't meet the criteria to be rewarded.
    NO_REWARD = 0.0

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
        if not cls.all_stores_slots_filled(solution):
            return cls.INVALID_SOLUTION_SCORE

        for employee in solution:
            if not cls.valid_employee_schedule(employee):
                return cls.INVALID_SOLUTION_SCORE

        return 0.0

    @classmethod
    def valid_employee_schedule(cls, employee: EmployeeSchedule) -> bool:
        """

        :param employee:
        :return:
        """
        return (
                cls.valid_slots_assignment(employee)
                and employee.has_enough_week_shifts()
                and cls.valid_stores_assignment(employee)
        )

    @classmethod
    def valid_stores_assignment(cls, employee: EmployeeSchedule) -> bool:
        """

        :param employee:
        :return:
        """
        assigned_store_ids = set()

        for weekday in range(cls.WEEK_SIZE):
            stores_by_day = employee.stores_by_day(weekday)

            if len(stores_by_day) > 1:
                return False

            assigned_store_ids.update(stores_by_day)

        return assigned_store_ids == employee.store_ids

    @classmethod
    def valid_slots_assignment(cls, employee: EmployeeSchedule) -> bool:
        """

        :param employee:
        :return:
        """
        for weekday in range(cls.WEEK_SIZE):
            slots_by_day = employee.slots_by_day(weekday)

            if (len(slots_by_day) > 2) or (any(slot in employee.slot_restrictions for slot in slots_by_day)):
                return False

        return True

    @classmethod
    def all_stores_slots_filled(cls, solution: list[EmployeeSchedule]) -> bool:
        """

        :param solution:
        :return:
        """
        store_ids = {store_id for employee in solution for store_id in employee.store_ids}

        expected_filled_slots_number = len(store_ids) * cls.SLOTS_IN_DAY * cls.WEEK_SIZE

        filled_slots = {shift for employee in solution for shift in employee.schedule.keys()}

        return expected_filled_slots_number == len(filled_slots)

    @classmethod
    def calculate_fitness_score(cls, solution: list[EmployeeSchedule]) -> float:
        """

        :param solution:
        :return:
        """
        fitness_score = 50.0

        for employee in solution:
            slot_bonus = cls.slot_preferences_bonus(employee)

            store_bonus = cls.store_preferences_bonus(employee)

            fitness_score += (slot_bonus + store_bonus)

        return fitness_score

    @classmethod
    def slot_preferences_bonus(cls, employee: EmployeeSchedule) -> float:
        """

        :param employee:
        :return:
        """
        number_slot_preferences = len(employee.store_preferences)

        if (employee.get_num_shifts_to_assign() <= number_slot_preferences) or (number_slot_preferences == 0):
            return cls.NO_REWARD

        number_of_met_slot_preferences = sum([1 for shift in employee.schedule if shift in employee.slot_preferences])

        return (number_of_met_slot_preferences / number_slot_preferences) * cls.SLOT_PREFERENCE_REWARD

    @classmethod
    def store_preferences_bonus(cls, employee: EmployeeSchedule) -> float:
        """

        :param employee:
        :return:
        """
        if len(employee.store_ids) == 1:
            return cls.NO_REWARD

        # TODO: employee.store_preferences -> str em vez de [str] (apenas uma preferência de loja)
        number_of_met_store_preferences = sum(
            [1 for store_id in employee.schedule.values() if store_id == employee.store_preferences[0]])

        return (number_of_met_store_preferences / employee.get_num_shifts_to_assign()) * cls.STORE_PREFERENCE_REWARD
