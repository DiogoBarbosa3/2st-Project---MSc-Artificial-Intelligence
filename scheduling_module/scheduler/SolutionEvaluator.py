from collections import defaultdict
from typing import List

from scheduling_module.domain.Configuration import Configuration
from scheduling_module.domain.StoresIdealEmployeeNumber import StoresIdealEmployeeNumber
from scheduling_module.domain.EmployeeSchedule import EmployeeSchedule
from scheduling_module.scheduler.SolutionValidator import SolutionValidator


class SolutionEvaluator:
    @classmethod
    def evaluate_fitness(cls, solution: List[EmployeeSchedule],
                         stores_ideal_employee_number: StoresIdealEmployeeNumber) -> float:
        """
        Evaluate the fitness of a solution, according to the hard and soft restrictions.

        :param:
            solution (list): The solution to evaluate.
            stores_ideal_employee_number (StoresIdealEmployeeNumber): The ideal number of employees by store and slot.

        :return:
            float: The fitness score of the solution.
        """
        if not SolutionValidator.hard_constraints_respected(solution):
            return Configuration.MINIMUM_SOLUTION_SCORE

        employees_per_store_slot = cls.employees_per_store_slot(solution)

        return cls.calculate_fitness_score(solution, employees_per_store_slot, stores_ideal_employee_number)

    @classmethod
    def calculate_fitness_score(cls, solution: List[EmployeeSchedule],
                                employees_per_store_slot: defaultdict[str, int],
                                stores_ideal_employee_number: StoresIdealEmployeeNumber) -> float:
        fitness_score = Configuration.MAXIMUM_SOLUTION_SCORE

        for employee in solution:
            slot_bonus = cls.slot_preferences_bonus(employee)

            store_bonus = cls.main_store_bonus(employee)

            fitness_score += slot_bonus + store_bonus

        number_employees_by_slot_penalty = cls.penalize_staff_discrepancy(
            employees_per_store_slot, stores_ideal_employee_number
        )

        fitness_score += number_employees_by_slot_penalty

        # Normalize the fitness score between 0 and 100
        max_score = Configuration.MAXIMUM_SOLUTION_SCORE
        min_score = Configuration.MINIMUM_SOLUTION_SCORE

        # Ensure the score is within bounds to avoid unexpected behavior
        fitness_score = max(min_score, min(fitness_score, max_score))

        normalized_score = (fitness_score - min_score) / (max_score - min_score) * 100

        return normalized_score

    @classmethod
    def slot_preferences_bonus(cls, employee: EmployeeSchedule) -> float:
        if not employee.has_slot_preferences():
            return Configuration.NO_REWARD

        unmet_preferences = sum(1 for shift in employee.schedule if shift not in employee.slot_preferences)

        return unmet_preferences / employee.get_weekly_num_slots() * Configuration.SLOT_PREFERENCE_PENALTY

    @classmethod
    def main_store_bonus(cls, employee: EmployeeSchedule) -> float:
        if employee.is_effective():
            return Configuration.NO_REWARD

        unmet_main_store = sum(1 for store_id in employee.schedule.values() if store_id != employee.main_store)

        return unmet_main_store / employee.get_weekly_num_slots() * Configuration.STORE_PREFERENCE_PENALTY

    @classmethod
    def penalize_staff_discrepancy(cls, employees_per_store_slot: defaultdict[str, int],
                                   stores_ideal_employee_number: StoresIdealEmployeeNumber) -> float:
        penalty = Configuration.NO_PENALTY
        for identifier, real_employees in employees_per_store_slot.items():
            ideal_employees = stores_ideal_employee_number.get_ideal_employees_number_by_store_and_slot(identifier)
            penalty += (abs(ideal_employees - real_employees) / ideal_employees
                        * Configuration.STORE_EMPLOYEES_NUMBER_PENALTY)

        return penalty

    @classmethod
    def employees_per_store_slot(cls, solution: List[EmployeeSchedule]) -> defaultdict[str, int]:
        real_employees_per_slot = defaultdict(int)
        for employee in solution:
            for shift, store_id in employee.schedule.items():
                identifier = f"{store_id}-{shift}"
                real_employees_per_slot[identifier] += 1

        return real_employees_per_slot
