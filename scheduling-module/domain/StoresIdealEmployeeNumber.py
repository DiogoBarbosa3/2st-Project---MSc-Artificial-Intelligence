class StoresIdealEmployeeNumber:
    def __init__(self):
        # Key: STORE-WEEKDAY-SLOT, Value: ideal number of employees
        self.idealEmployeesNumberByStoreAndSlot = {}

    def add_value(self, key, num_employees):
        self.idealEmployeesNumberByStoreAndSlot[key] = num_employees

    def get_idealEmployeesNumberByStoreAndSlot(self, key):
        return self.idealEmployeesNumberByStoreAndSlot[key]
