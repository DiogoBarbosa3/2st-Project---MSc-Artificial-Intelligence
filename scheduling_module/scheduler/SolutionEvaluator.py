from collections import defaultdict
from typing import List, Tuple

from scheduling_module.domain.Configuration import Configuration
from scheduling_module.domain.StoresIdealEmployeeNumber import StoresIdealEmployeeNumber
from scheduling_module.domain.EmployeeSchedule import EmployeeSchedule
from scheduling_module.scheduler.SolutionValidator import SolutionValidator
from scheduling_module.scheduler.models.advanced_report_info import AdvancedReportInfo
from scheduling_module.scheduler.models.employee_report_information import EmployeeReportInformation
from scheduling_module.scheduler.models.simple_report_info import SimpleReportInfo


class SolutionEvaluator:
    def __init__(self):
        self.simple_report_info: SimpleReportInfo = SimpleReportInfo()
        self.advanced_report_info: AdvancedReportInfo = AdvancedReportInfo()
        self.stores_id: set[str] = set()

    def register_store(self, store_id: str):
        self.stores_id.add(store_id)

    def evaluate_fitness(self, solution: List[EmployeeSchedule],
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
            self.calculate_fitness_score_and_employee_counts(solution)
        )

        fitness_score += (
            self.penalize_staff_discrepancy(employees_per_store_slot, stores_ideal_employee_number)
        )

        self.fill_stores_total_slots()

        normalized_score = (
            SolutionEvaluator.normalize_score(
                fitness_score, Configuration.MINIMUM_SOLUTION_SCORE, Configuration.MAXIMUM_SOLUTION_SCORE)
        )

        return (normalized_score,)

    def calculate_fitness_score_and_employee_counts(self, solution: List[EmployeeSchedule]) -> Tuple[
        float, defaultdict[str, int]]:
        fitness_score = Configuration.MAXIMUM_SOLUTION_SCORE
        employees_per_store_slot = defaultdict(int)

        for employee in solution:
            fitness_score += self.calculate_employee_penalty(employee)

            for shift, store_id in employee.schedule.items():
                self.register_store(store_id)
                identifier = f"{store_id}-{shift}"
                employees_per_store_slot[identifier] += 1

        return fitness_score, employees_per_store_slot

    def slot_preferences_penalty(self, employee: EmployeeSchedule) -> float:
        if not employee.has_slot_preferences():
            return Configuration.NO_REWARD

        total_slots = len(employee.get_slot_preferences())

        unmet_preferences = total_slots - len(
            [shift for shift in employee.schedule if shift in employee.slot_preferences])

        self.fill_slot_preference_information(employee.employee_id, unmet_preferences, total_slots)

        return unmet_preferences / total_slots * Configuration.SLOT_PREFERENCE_PENALTY

    def main_store_penalty(self, employee: EmployeeSchedule) -> float:
        if employee.is_effective():
            return Configuration.NO_REWARD

        unmet_main_store = sum(1 for store_id in employee.schedule.values() if store_id != employee.main_store)

        total_slots = employee.get_weekly_num_slots()

        self.fill_main_store_information(employee.employee_id, unmet_main_store, total_slots)

        return unmet_main_store / total_slots * Configuration.STORE_PREFERENCE_PENALTY

    def __non_consecutive_shifts_penalty(self, employee: EmployeeSchedule) -> float:
        penalty = Configuration.NO_PENALTY

        for weekday in range(Configuration.WEEK_SIZE):
            shifts = employee.get_day_shifts(weekday)

            if not shifts or len(shifts) == 1:
                continue

            if not SolutionEvaluator.__are_shifts_adjacent_or_in_preferences(shifts[0], shifts[1],
                                                                             employee.slot_preferences):
                penalty += Configuration.NON_CONSECUTIVE_SHIFTS_PENALTY
                self.fill_non_consecutive_shifts_information(employee.employee_id, shifts)

        return penalty

    @staticmethod
    def __are_shifts_adjacent_or_in_preferences(shift_a: str, shift_b: str, preferences: List[str]) -> bool:
        day_a, slot_a = shift_a.split("-")
        day_b, slot_b = shift_b.split("-")

        if day_a != day_b:
            return False

        if abs(int(slot_a) - int(slot_b)) != 1:
            return shift_a in preferences and shift_b in preferences

        return True

    def penalize_staff_discrepancy(self, employees_per_store_slot: defaultdict[str, int],
                                   stores_ideal_employee_number: StoresIdealEmployeeNumber) -> float:
        penalty = Configuration.NO_PENALTY
        for identifier, real_employees in employees_per_store_slot.items():
            ideal_employees = stores_ideal_employee_number.get_ideal_employees_number_by_store_and_slot(identifier)

            employee_difference = ideal_employees - real_employees

            if employee_difference < 0:
                self.simple_report_info.store_information.increase_store_slots_underfitting()
            elif employee_difference > 0:
                self.simple_report_info.store_information.increase_store_slots_overfitting()

            penalty += (abs(employee_difference) / ideal_employees
                        * Configuration.STORE_EMPLOYEES_NUMBER_PENALTY)

        return penalty

    def calculate_employee_penalty(self, employee: EmployeeSchedule) -> float:
        return (
                self.slot_preferences_penalty(employee) +
                self.main_store_penalty(employee) +
                SolutionEvaluator.__non_consecutive_shifts_penalty(employee)
        )

    @staticmethod
    def normalize_score(fitness_score: float, min_score: float, max_score: float) -> float:
        fitness_score = max(min_score, min(fitness_score, max_score))

        normalized_score = (fitness_score - min_score) / (max_score - min_score) * 100

        return normalized_score

    def fill_stores_total_slots(self) -> None:
        total_slots = len(self.stores_id) * Configuration.SLOTS_IN_DAY * Configuration.WEEK_SIZE

        self.simple_report_info.store_information.set_store_slots_total(total_slots)

    def fill_main_store_information(self, employee_id: int, unmet_main_store: int, total_slots: int) -> None:
        self.simple_report_info.employee_information.increase_main_store_total(total_slots)
        self.simple_report_info.employee_information.increase_main_store_unattended(unmet_main_store)

        if employee_id in self.advanced_report_info.information_by_employee:
            self.advanced_report_info.information_by_employee[employee_id].increase_main_store_total(total_slots)
            self.advanced_report_info.information_by_employee[employee_id].increase_main_store_unattended(
                unmet_main_store)
        else:
            self.advanced_report_info.information_by_employee[employee_id] = EmployeeReportInformation()
            self.advanced_report_info.information_by_employee[employee_id].increase_main_store_total(total_slots)
            self.advanced_report_info.information_by_employee[employee_id].increase_main_store_unattended(
                unmet_main_store)

    def fill_slot_preference_information(self, employee_id: int, unmet_preferences: int, total_slots: int) -> None:
        self.simple_report_info.employee_information.increase_slot_preferences_total(total_slots)
        self.simple_report_info.employee_information.increase_slot_preferences_unattended(unmet_preferences)

        if employee_id in self.advanced_report_info.information_by_employee:
            self.advanced_report_info.information_by_employee[employee_id].increase_slot_preferences_total(total_slots)
            self.advanced_report_info.information_by_employee[employee_id].increase_slot_preferences_unattended(
                unmet_preferences)
        else:
            self.advanced_report_info.information_by_employee[employee_id] = EmployeeReportInformation()
            self.advanced_report_info.information_by_employee[employee_id].increase_slot_preferences_total(total_slots)
            self.advanced_report_info.information_by_employee[employee_id].increase_slot_preferences_unattended(
                unmet_preferences)

    def fill_non_consecutive_shifts_information(self, employee_id: int, shifts: List[str]) -> None:
        self.simple_report_info.employee_information.add_non_consecutive_shifts(shifts)

        if employee_id in self.advanced_report_info.information_by_employee:
            self.advanced_report_info.information_by_employee[employee_id].add_non_consecutive_shifts(shifts)
        else:
            self.advanced_report_info.information_by_employee[employee_id] = EmployeeReportInformation()
            self.advanced_report_info.information_by_employee[employee_id].add_non_consecutive_shifts(shifts)