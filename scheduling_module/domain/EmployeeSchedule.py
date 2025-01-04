from scheduling_module.Utils import get_week_day_from_shift
from scheduling_module.domain.Configuration import Configuration


class EmployeeSchedule:
    def __init__(
            self,
            employee_id: int,
            weekly_hours: int,
            store_ids: list[str],
            slot_restrictions: list[str],
            slot_preferences: list[str],
            main_store: str):
        self.employee_id = employee_id  # Unique identifier
        self.weekly_hours = weekly_hours  # Number of hours the employee must work per week
        self.store_ids = store_ids  # List of store_ids strings
        self.slot_restrictions = slot_restrictions  # List of slots strings
        self.slot_preferences = slot_preferences  # List of slots strings
        self.main_store = main_store  # store_id string
        self.schedule = {}  # Key: WEEKDAY-SLOT, Value: store_id
        self.occupied_days = set()  # Days in which the employee will work

    def __copy__(self):
        return EmployeeSchedule(self.employee_id,
                                self.weekly_hours,
                                self.store_ids,
                                self.slot_restrictions,
                                self.slot_preferences,
                                self.main_store)

    def __repr__(self):
        sorted_schedule = {k: v for k, v in sorted(self.schedule.items(), key=lambda item: item[0])}
        sorted_restrictions = sorted(self.slot_restrictions)
        sorted_stores = sorted(self.store_ids)
        return (f"Employee: {self.employee_id}, \n"
                f"Weekly Hours: {self.weekly_hours}, \n"
                f"Store IDs: {sorted_stores}, \n"
                f"Slot Restrictions: {sorted_restrictions}, \n"
                f"Schedule: {sorted_schedule}, \n"
                f"Number of Shifts: {len(self.schedule)}")

    def add_shift(self, key: str, store_id: str):
        if self.can_cover_shift(store_id, key):
            self.schedule[key] = store_id
            self.occupied_days.add(get_week_day_from_shift(key))
            return True
        else:
            return False

    def get_schedule(self):
        return self.schedule

    def get_store_of_the_day_or_none(self, weekday: int):
        for key, store_id in self.schedule.items():
            if int(key.split("-")[0]) == weekday:
                return store_id
        return None

    def get_scheduled_store_for_slot(self, key: str):
        return self.schedule.get(key, Configuration.NO_STORE_ASSIGNED)

    def get_assignable_slots(self):
        return [f"{weekday}-{slot}"
                for weekday in range(7)
                for slot in range(4)
                if f"{weekday}-{slot}" not in self.slot_restrictions
                and f"{weekday}-{slot}" not in self.schedule.keys()
                and len(self.slots_by_day(weekday)) < Configuration.MAX_SHIFTS_PER_DAY]

    def get_weekly_num_slots(self) -> int:
        return self.weekly_hours // Configuration.SHIFT_HOURS

    def get_num_shifts_to_assign(self):
        return self.weekly_hours // Configuration.SHIFT_HOURS - len(self.schedule)

    def has_correct_number_shifts(self):
        return len(self.schedule) == self.weekly_hours // Configuration.SHIFT_HOURS

    def get_day_shifts(self, weekday: int):
        return [self.schedule[key] for key in self.schedule if get_week_day_from_shift(key) == weekday]

    def can_cover_shift(self, store_id: str, slot: str):
        weekday = int(slot.split("-")[0])

        if self.has_correct_number_shifts():
            return False
        if store_id not in self.store_ids:
            return False
        if slot in self.slot_restrictions:
            return False
        if weekday not in self.occupied_days:
            if self.has_max_occupied_days_in_week():
                return False
        if self.employee_already_assigned_to_another_store_in_same_day(store_id, weekday):
            return False
        if self.has_max_number_of_shifts_per_day_assigned(weekday):
            return False
        return True

    def has_max_occupied_days_in_week(self):
        return len(self.occupied_days) >= Configuration.MAXIMUM_WORK_DAYS_PER_WEEK

    def employee_already_assigned_to_another_store_in_same_day(self, store_id: str, weekday: int):
        for key in self.schedule:
            if get_week_day_from_shift(key) == weekday and store_id != self.get_scheduled_store_for_slot(key):
                return True
        return False

    def has_max_number_of_shifts_per_day_assigned(self, weekday: int):
        return len(self.slots_by_day(weekday)) == Configuration.MAX_SHIFTS_PER_DAY

    def stores_by_day(self, weekday: int) -> set[str]:
        store_ids = set()
        for key, store_id in self.schedule.items():
            if int(key.split("-")[0]) == weekday:
                store_ids.add(store_id)

        return store_ids

    def slots_by_day(self, weekday: int) -> list[str]:
        slots = []
        for key in self.schedule.keys():
            if int(key.split("-")[0]) == weekday:
                slots.append(key)

        return slots

    def is_effective(self) -> bool:
        return len(self.store_ids) == 1

    def has_slot_preferences(self) -> bool:
        return len(self.slot_preferences) > 0

    def get_slot_preferences(self) -> list[str]:
        return self.slot_preferences

    def get_occupied_days(self) -> set[int]:
        return self.occupied_days

    def slots_respect_restrictions(self, slots: list[str]) -> bool:
        return not any(slot in self.slot_restrictions for slot in slots)

    def daily_limit_respected(self, weekday: int) -> bool:
        return len(self.slots_by_day(weekday)) <= Configuration.MAX_SHIFTS_PER_DAY

    def valid_slot_assignment(self, shift: str) -> bool:
        return shift not in self.slot_restrictions

    def __eq__(self, other):
        if not isinstance(other, EmployeeSchedule):
            return NotImplemented
        return self.employee_id == other.employee_id

    def __hash__(self):
        return hash(self.employee_id)
