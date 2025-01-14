from typing import List


class EmployeeReportInformation:
    def __init__(self):
        self.main_store_unattended: int = 0
        self.main_store_total: int = 0
        self.slot_preferences_unattended: int = 0
        self.slot_preferences_total: int = 0
        self.non_consecutive_shifts = []

    def increase_main_store_unattended(self, main_store_unattended: int):
        self.main_store_unattended += main_store_unattended

    def increase_main_store_total(self, main_store_total_increase: int):
        self.main_store_total += main_store_total_increase

    def increase_slot_preferences_unattended(self, slot_preferences_unattended: int):
        self.slot_preferences_unattended += slot_preferences_unattended

    def increase_slot_preferences_total(self, slot_preferences_total_increase: int):
        self.slot_preferences_total += slot_preferences_total_increase

    def add_non_consecutive_shifts(self, shifts: List[str]):
        self.non_consecutive_shifts.append(shifts)
