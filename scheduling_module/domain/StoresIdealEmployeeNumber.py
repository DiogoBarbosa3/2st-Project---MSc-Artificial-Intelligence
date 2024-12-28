class StoresIdealEmployeeNumber:
    # The default number of employees by store slot.
    DEFAULT_EMPLOYEES_NUMBER = 5

    def __init__(self):
        # Key: STORE-WEEKDAY-SLOT, Value: ideal number of employees
        self.idealEmployeesNumberByStoreAndSlot = {}

    def add_value(self, key: str, num_employees: int):
        self.idealEmployeesNumberByStoreAndSlot[key] = num_employees

    def get_ideal_employees_number_by_store_and_slot(self, key: str) -> int:
        return self.idealEmployeesNumberByStoreAndSlot.get(key, self.DEFAULT_EMPLOYEES_NUMBER)

    def __repr__(self):
        return f"StoresIdealEmployeeNumber({self.idealEmployeesNumberByStoreAndSlot})"
