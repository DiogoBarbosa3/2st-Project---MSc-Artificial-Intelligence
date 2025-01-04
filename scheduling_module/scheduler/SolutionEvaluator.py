from collections import defaultdict
from typing import List, Tuple

from scheduling_module.domain.Configuration import Configuration
from scheduling_module.domain.StoresIdealEmployeeNumber import StoresIdealEmployeeNumber
from scheduling_module.domain.EmployeeSchedule import EmployeeSchedule
from scheduling_module.scheduler.SolutionValidator import SolutionValidator


class SolutionEvaluator:
    @staticmethod
    def evaluate_fitness(solution: List[EmployeeSchedule],
                         stores_ideal_employee_number: StoresIdealEmployeeNumber) -> Tuple[float]:
        """
        Evaluate the fitness of a solution, according to the hard and soft restrictions.
        :param:
            solution (list): The solution to evaluate.
            stores_ideal_employee_number (StoresIdealEmployeeNumber): The ideal number of employees by store and slot.
        :return:
            Tuple[float]: The fitness score of the solution.
        """
        if not SolutionValidator.hard_constraints_respected(solution):
            return (Configuration.MINIMUM_SOLUTION_SCORE,)

        fitness_score, employees_per_store_slot = (
            SolutionEvaluator.calculate_fitness_score_and_employee_counts(solution)
        )

        fitness_score += (
            SolutionEvaluator.penalize_staff_discrepancy(employees_per_store_slot, stores_ideal_employee_number)
        )

        normalized_score = (
            SolutionEvaluator.normalize_score(
            fitness_score, Configuration.MINIMUM_SOLUTION_SCORE, Configuration.MAXIMUM_SOLUTION_SCORE)
        )

        return (normalized_score,)

    @staticmethod
    def calculate_fitness_score_and_employee_counts(solution: List[EmployeeSchedule]) -> Tuple[
        float, defaultdict[str, int]]:
        fitness_score = Configuration.MAXIMUM_SOLUTION_SCORE
        employees_per_store_slot = defaultdict(int)

        for employee in solution:
            fitness_score += SolutionEvaluator.calculate_employee_penalty(employee)

            for shift, store_id in employee.schedule.items():
                identifier = f"{store_id}-{shift}"
                employees_per_store_slot[identifier] += 1

        return fitness_score, employees_per_store_slot

    @staticmethod
    def slot_preferences_penalty(employee: EmployeeSchedule) -> float:
        if not employee.has_slot_preferences():
            return Configuration.NO_REWARD

        unmet_preferences = len([shift for shift in employee.schedule if shift not in employee.slot_preferences])

        return unmet_preferences / len(employee.get_slot_preferences()) * Configuration.SLOT_PREFERENCE_PENALTY

    @staticmethod
    def main_store_penalty(employee: EmployeeSchedule) -> float:
        if employee.is_effective():
            return Configuration.NO_REWARD

        unmet_main_store = sum(1 for store_id in employee.schedule.values() if store_id != employee.main_store)

        return unmet_main_store / employee.get_weekly_num_slots() * Configuration.STORE_PREFERENCE_PENALTY

    @staticmethod
    def penalize_staff_discrepancy(employees_per_store_slot: defaultdict[str, int],
                                   stores_ideal_employee_number: StoresIdealEmployeeNumber) -> float:
        penalty = Configuration.NO_PENALTY
        for identifier, real_employees in employees_per_store_slot.items():
            ideal_employees = stores_ideal_employee_number.get_ideal_employees_number_by_store_and_slot(identifier)

            penalty += (abs(ideal_employees - real_employees) / ideal_employees
                        * Configuration.STORE_EMPLOYEES_NUMBER_PENALTY)

        return penalty

    @staticmethod
    def calculate_employee_penalty(employee: EmployeeSchedule) -> float:
        return SolutionEvaluator.slot_preferences_penalty(employee) + SolutionEvaluator.main_store_penalty(employee)

    @staticmethod
    def normalize_score(fitness_score: float, min_score: float, max_score: float) -> float:
        fitness_score = max(min_score, min(fitness_score, max_score))

        normalized_score = (fitness_score - min_score) / (max_score - min_score) * 100

        return normalized_score
