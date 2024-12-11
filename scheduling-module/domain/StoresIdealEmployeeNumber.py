class StoresIdealEmployeeNumber:
    def __init__(self):
        # Key: STORE-WEEKDAY-SLOT, Value: ideal number of employees
        self.idealEmployeesNumberByStoreAndSlot = {}

    def add_value(self, key: str, num_employees: int):
        self.idealEmployeesNumberByStoreAndSlot[key] = num_employees

    def get_ideal_employees_number_by_store_and_slot(self, key: str):
        return self.idealEmployeesNumberByStoreAndSlot[key]

    def __repr__(self):
        return f"StoresIdealEmployeeNumber({self.idealEmployeesNumberByStoreAndSlot})"


# TEMPORARY EXAMPLE OF USAGE
storesIdealEmployeeNumber = StoresIdealEmployeeNumber()
storesIdealEmployeeNumber.add_value("A1-1-1", 2)
storesIdealEmployeeNumber.add_value("A1-1-2", 3)
storesIdealEmployeeNumber.add_value("A1-1-3", 4)
storesIdealEmployeeNumber.add_value("A1-1-4", 2)
storesIdealEmployeeNumber.add_value("A1-2-1", 5)
storesIdealEmployeeNumber.add_value("A1-2-2", 6)
storesIdealEmployeeNumber.add_value("A1-2-3", 7)
storesIdealEmployeeNumber.add_value("A1-2-4", 5)
storesIdealEmployeeNumber.add_value("A2-1-1", 2)
storesIdealEmployeeNumber.add_value("A2-1-2", 3)
storesIdealEmployeeNumber.add_value("A2-1-3", 4)
storesIdealEmployeeNumber.add_value("A2-1-4", 2)
storesIdealEmployeeNumber.add_value("A2-2-1", 5)
storesIdealEmployeeNumber.add_value("A2-2-2", 6)
storesIdealEmployeeNumber.add_value("A2-2-3", 7)
storesIdealEmployeeNumber.add_value("A2-2-4", 5)

# Print some values along with the expected output in this format: key -> expected_output -> actual_output
print("A1-1-1 -> expect: 2 ; got: ", storesIdealEmployeeNumber.get_ideal_employees_number_by_store_and_slot("A1-1-1"))
print("A1-1-2 -> expect: 3 ; got: ", storesIdealEmployeeNumber.get_ideal_employees_number_by_store_and_slot("A1-1-2"))
print("A1-1-3 -> expect: 4 ; got: ", storesIdealEmployeeNumber.get_ideal_employees_number_by_store_and_slot("A1-1-3"))
print("A1-1-4 -> expect: 2 ; got: ", storesIdealEmployeeNumber.get_ideal_employees_number_by_store_and_slot("A1-1-4"))
print("A1-2-1 -> expect: 5 ; got: ", storesIdealEmployeeNumber.get_ideal_employees_number_by_store_and_slot("A1-2-1"))
print("A1-2-2 -> expect: 6 ; got: ", storesIdealEmployeeNumber.get_ideal_employees_number_by_store_and_slot("A1-2-2"))
print("A1-2-3 -> expect: 7 ; got: ", storesIdealEmployeeNumber.get_ideal_employees_number_by_store_and_slot("A1-2-3"))
print("A1-2-4 -> expect: 5 ; got: ", storesIdealEmployeeNumber.get_ideal_employees_number_by_store_and_slot("A1-2-4"))
print("A2-1-1 -> expect: 2 ; got: ", storesIdealEmployeeNumber.get_ideal_employees_number_by_store_and_slot("A2-1-1"))
print("A2-1-2 -> expect: 3 ; got: ", storesIdealEmployeeNumber.get_ideal_employees_number_by_store_and_slot("A2-1-2"))
print("A2-1-3 -> expect: 4 ; got: ", storesIdealEmployeeNumber.get_ideal_employees_number_by_store_and_slot("A2-1-3"))

print(storesIdealEmployeeNumber)
