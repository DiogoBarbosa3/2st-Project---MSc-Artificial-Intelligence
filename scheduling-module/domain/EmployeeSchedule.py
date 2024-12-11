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


# TEMPORARY EXAMPLE OF USAGE
employee = EmployeeSchedule(1, 40, ["1", "2"],
                            ["1", "2"], ["3-1", "3-2", "4-1", "4-2", "5-3", "5-4"],
                            ["1", "2"], 1)

employee.add_schedule("1-1", '1')
employee.add_schedule("1-2", '1')
employee.add_schedule("3-1", '2')
employee.add_schedule("3-2", '2')
employee.add_schedule("4-1", '1')
employee.add_schedule("4-2", '1')

# Print random values along with the expected output in this format: key -> expected_output -> actual_output
print("1-1 -> expect: 1 ; got: ", employee.get_schedule("1-1"))
print("1-2 -> expect: 1 ; got: ", employee.get_schedule("1-2"))
print("3-1 -> expect: 2 ; got: ", employee.get_schedule("3-1"))
print("3-2 -> expect: 2 ; got: ", employee.get_schedule("3-2"))
print("4-1 -> expect: 1 ; got: ", employee.get_schedule("4-1"))
print("4-2 -> expect: 1 ; got: ", employee.get_schedule("4-2"))
print("5-3 -> expect: -1 ; got: ", employee.get_schedule("5-3"))
print("5-4 -> expect: -1 ; got: ", employee.get_schedule("5-4"))

print(employee)
