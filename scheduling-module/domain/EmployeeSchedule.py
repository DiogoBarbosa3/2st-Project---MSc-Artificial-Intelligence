class EmployeeSchedule:
    # Define a constant
    NO_STORE_ASSIGNED = -1

    def __init__(self, employee_id: int, weekly_hours: int, store_ids: list[str], slot_restrictions: list[str],
                 slot_preferences: list[str],
                 store_preferences: list[str],
                 priority: int):
        self.employee_id = employee_id  # Unique identifier
        self.weekly_hours = weekly_hours  # Number of hours the employee must work per week
        self.store_ids = store_ids  # List of store_ids strings
        self.slot_restrictions = slot_restrictions  # List of slots strings
        self.slot_preferences = slot_preferences  # List of slots strings
        self.store_preferences = store_preferences  # List of store_ids strings
        self.priority = priority  # Value between 1 and 5 (5 is the highest priority)
        self.schedule = {}  # Key: WEEKDAY-SLOT, Value: store_id

    def __repr__(self):
        return f"Employee({self.employee_id}, Schedule: {self.schedule})"

    def add_schedule(self, key: str, store_id: str):
        self.schedule[key] = store_id

    def get_schedule(self, key: str):
        return self.schedule.get(key, self.NO_STORE_ASSIGNED)
