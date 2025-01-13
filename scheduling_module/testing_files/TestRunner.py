from scheduling_module.domain.Configuration import Configuration
from scheduling_module.domain.EmployeeSchedule import EmployeeSchedule
from scheduling_module.domain.StoresIdealEmployeeNumber import StoresIdealEmployeeNumber
from scheduling_module.scheduler.genetic_algorithm.GeneticShiftScheduler import GeneticShiftScheduler
from scheduling_module.scheduler.SolutionCreator import SolutionCreator
from scheduling_module.scheduler.SolutionEvaluator import SolutionEvaluator
import json
import time


def print_solution_temp(solution: list[EmployeeSchedule]):
    """
    Process the solution to organize and print the schedule by store and slot.

    :param solution: List of EmployeeSchedule objects.
    """
    # Create a DS to store the solution by store like STORE_ID: (Slot, List of Employee IDs)
    helper_ds = {}
    for employeePrint in solution:
        for slot, store_id in employeePrint.schedule.items():
            if store_id not in helper_ds:
                helper_ds[store_id] = {}
            if slot not in helper_ds[store_id]:
                helper_ds[store_id][slot] = []
            helper_ds[store_id][slot].append(employeePrint.employee_id)

    # Sort the solution by store
    sorted_solution = {k: v for k, v in sorted(helper_ds.items(), key=lambda item: item[0])}

    # Sort the slots by weekday and slot inside each store
    for store_id, slots in sorted_solution.items():
        sorted_solution[store_id] = {k: v for k, v in sorted(slots.items(), key=lambda item: item[0])}

    # Pretty print the solution (for "S1" store only, as per your example)
    for store_id, slots in sorted_solution.items():
        print(f"Store: {store_id}")
        for slot, employee_ids in slots.items():
            print(f"Slot: {slot}, Employees: {employee_ids}")
        print("\n")


def has_more_than_max_shifts_in_any_day(employee):
    for day in range(7):
        shifts = 0
        for key in employee.schedule.keys():
            if int(key.split("-")[0]) == day:
                shifts += 1
        if shifts > Configuration.MAX_SHIFTS_PER_DAY:
            return True


def works_in_non_assignable_store(employee):
    for key in employee.schedule.keys():
        if employee.schedule[key] not in employee.store_ids:
            return True


def perform_major_checks(solution: list[EmployeeSchedule]):
    for employee in solution:
        if not employee.has_correct_number_shifts():
            print(f"\033[91mEmployee {employee} \n does not have enough shifts assigned \n\033[0m")
        if has_more_than_max_shifts_in_any_day(employee):
            print(
                f"\033[91mEmployee {employee} \n has more than {Configuration.MAX_SHIFTS_PER_DAY} shifts in a day \n\033[0m")
        if works_in_non_assignable_store(employee):
            print(f"\033[91mEmployee {employee} \n works in a non-assignable store \n\033[0m")


def load_employees_from_json(file_path: str) -> list[EmployeeSchedule]:
    with open(file_path, 'r') as file:
        data = json.load(file)

    employees = []
    for emp_data in data:
        employee = EmployeeSchedule(
            employee_id=emp_data["employee_id"],
            weekly_hours=emp_data["weekly_hours"],
            store_ids=emp_data["store_ids"],
            slot_restrictions=emp_data["slot_restrictions"],
            slot_preferences=emp_data["slot_preferences"],
            main_store=emp_data["main_store"]
        )
        employees.append(employee)
    return employees


def create_stores_ideal_number() -> StoresIdealEmployeeNumber:
    stores_ideal_employee_number = StoresIdealEmployeeNumber()

    # Add some sample values
    stores_ideal_employee_number.add_value("S1-0-1", 1)
    stores_ideal_employee_number.add_value("S1-0-2", 1)
    stores_ideal_employee_number.add_value("S1-0-3", 1)
    stores_ideal_employee_number.add_value("S1-0-4", 1)
    stores_ideal_employee_number.add_value("S1-1-1", 1)
    stores_ideal_employee_number.add_value("S1-1-2", 1)
    stores_ideal_employee_number.add_value("S1-1-3", 1)
    stores_ideal_employee_number.add_value("S1-1-4", 1)
    stores_ideal_employee_number.add_value("S1-2-1", 1)
    stores_ideal_employee_number.add_value("S1-2-2", 1)
    stores_ideal_employee_number.add_value("S1-2-3", 1)
    stores_ideal_employee_number.add_value("S1-2-4", 1)
    stores_ideal_employee_number.add_value("S1-3-1", 1)
    stores_ideal_employee_number.add_value("S1-3-2", 1)
    stores_ideal_employee_number.add_value("S1-3-3", 1)
    stores_ideal_employee_number.add_value("S1-3-4", 1)
    stores_ideal_employee_number.add_value("S1-4-1", 1)
    stores_ideal_employee_number.add_value("S1-4-2", 1)
    stores_ideal_employee_number.add_value("S1-4-3", 1)
    stores_ideal_employee_number.add_value("S1-4-4", 1)
    stores_ideal_employee_number.add_value("S1-5-1", 1)
    stores_ideal_employee_number.add_value("S1-5-2", 1)
    stores_ideal_employee_number.add_value("S1-5-3", 1)
    stores_ideal_employee_number.add_value("S1-5-4", 1)
    stores_ideal_employee_number.add_value("S1-6-1", 1)
    stores_ideal_employee_number.add_value("S1-6-2", 1)
    stores_ideal_employee_number.add_value("S1-6-3", 1)
    stores_ideal_employee_number.add_value("S1-6-4", 1)
    stores_ideal_employee_number.add_value("S2-0-1", 8)
    stores_ideal_employee_number.add_value("S2-0-2", 9)
    stores_ideal_employee_number.add_value("S2-0-3", 9)
    stores_ideal_employee_number.add_value("S2-0-4", 5)
    stores_ideal_employee_number.add_value("S2-1-1", 9)
    stores_ideal_employee_number.add_value("S2-1-2", 8)
    stores_ideal_employee_number.add_value("S2-1-3", 8)
    stores_ideal_employee_number.add_value("S2-1-4", 2)
    stores_ideal_employee_number.add_value("S2-2-1", 8)
    stores_ideal_employee_number.add_value("S2-2-2", 8)
    stores_ideal_employee_number.add_value("S2-2-3", 7)
    stores_ideal_employee_number.add_value("S2-2-4", 4)
    stores_ideal_employee_number.add_value("S2-3-1", 8)
    stores_ideal_employee_number.add_value("S2-3-2", 8)
    stores_ideal_employee_number.add_value("S2-3-3", 3)
    stores_ideal_employee_number.add_value("S2-3-4", 4)
    stores_ideal_employee_number.add_value("S2-4-1", 6)
    stores_ideal_employee_number.add_value("S2-4-2", 4)
    stores_ideal_employee_number.add_value("S2-4-3", 3)
    stores_ideal_employee_number.add_value("S2-4-4", 8)
    stores_ideal_employee_number.add_value("S2-5-1", 3)
    stores_ideal_employee_number.add_value("S2-5-2", 3)
    stores_ideal_employee_number.add_value("S2-5-3", 8)
    stores_ideal_employee_number.add_value("S2-5-4", 10)
    stores_ideal_employee_number.add_value("S2-6-1", 10)
    stores_ideal_employee_number.add_value("S2-6-2", 9)
    stores_ideal_employee_number.add_value("S2-6-3", 6)
    stores_ideal_employee_number.add_value("S2-6-4", 4)
    stores_ideal_employee_number.add_value("S3-0-1", 6)
    stores_ideal_employee_number.add_value("S3-0-2", 2)
    stores_ideal_employee_number.add_value("S3-0-3", 7)
    stores_ideal_employee_number.add_value("S3-0-4", 6)
    stores_ideal_employee_number.add_value("S3-1-1", 7)
    stores_ideal_employee_number.add_value("S3-1-2", 5)
    stores_ideal_employee_number.add_value("S3-1-3", 3)
    stores_ideal_employee_number.add_value("S3-1-4", 2)
    stores_ideal_employee_number.add_value("S3-2-1", 7)
    stores_ideal_employee_number.add_value("S3-2-2", 6)
    stores_ideal_employee_number.add_value("S3-2-3", 2)
    stores_ideal_employee_number.add_value("S3-2-4", 2)
    stores_ideal_employee_number.add_value("S3-3-1", 2)
    stores_ideal_employee_number.add_value("S3-3-2", 8)
    stores_ideal_employee_number.add_value("S3-3-3", 4)
    stores_ideal_employee_number.add_value("S3-3-4", 9)
    stores_ideal_employee_number.add_value("S3-4-1", 6)
    stores_ideal_employee_number.add_value("S3-4-2", 6)
    stores_ideal_employee_number.add_value("S3-4-3", 6)
    stores_ideal_employee_number.add_value("S3-4-4", 8)
    stores_ideal_employee_number.add_value("S3-5-1", 5)
    stores_ideal_employee_number.add_value("S3-5-2", 5)
    stores_ideal_employee_number.add_value("S3-5-3", 7)
    stores_ideal_employee_number.add_value("S3-5-4", 3)
    stores_ideal_employee_number.add_value("S3-6-1", 7)
    stores_ideal_employee_number.add_value("S3-6-2", 2)
    stores_ideal_employee_number.add_value("S3-6-3", 10)
    stores_ideal_employee_number.add_value("S3-6-4", 7)
    stores_ideal_employee_number.add_value("S4-0-1", 4)
    stores_ideal_employee_number.add_value("S4-0-2", 9)
    stores_ideal_employee_number.add_value("S4-0-3", 5)
    stores_ideal_employee_number.add_value("S4-0-4", 2)
    stores_ideal_employee_number.add_value("S4-1-1", 4)
    stores_ideal_employee_number.add_value("S4-1-2", 2)
    stores_ideal_employee_number.add_value("S4-1-3", 6)
    stores_ideal_employee_number.add_value("S4-1-4", 2)
    stores_ideal_employee_number.add_value("S4-2-1", 3)
    stores_ideal_employee_number.add_value("S4-2-2", 5)
    stores_ideal_employee_number.add_value("S4-2-3", 6)
    stores_ideal_employee_number.add_value("S4-2-4", 5)
    stores_ideal_employee_number.add_value("S4-3-1", 10)
    stores_ideal_employee_number.add_value("S4-3-2", 7)
    stores_ideal_employee_number.add_value("S4-3-3", 2)
    stores_ideal_employee_number.add_value("S4-3-4", 3)
    stores_ideal_employee_number.add_value("S4-4-1", 4)
    stores_ideal_employee_number.add_value("S4-4-2", 10)
    stores_ideal_employee_number.add_value("S4-4-3", 7)
    stores_ideal_employee_number.add_value("S4-4-4", 9)
    stores_ideal_employee_number.add_value("S4-5-1", 4)
    stores_ideal_employee_number.add_value("S4-5-2", 4)
    stores_ideal_employee_number.add_value("S4-5-3", 6)
    stores_ideal_employee_number.add_value("S4-5-4", 8)
    stores_ideal_employee_number.add_value("S4-6-1", 3)
    stores_ideal_employee_number.add_value("S4-6-2", 2)
    stores_ideal_employee_number.add_value("S4-6-3", 9)
    stores_ideal_employee_number.add_value("S4-6-4", 8)
    stores_ideal_employee_number.add_value("S5-0-1", 5)
    stores_ideal_employee_number.add_value("S5-0-2", 8)
    stores_ideal_employee_number.add_value("S5-0-3", 4)
    stores_ideal_employee_number.add_value("S5-0-4", 10)
    stores_ideal_employee_number.add_value("S5-1-1", 4)
    stores_ideal_employee_number.add_value("S5-1-2", 9)
    stores_ideal_employee_number.add_value("S5-1-3", 4)
    stores_ideal_employee_number.add_value("S5-1-4", 4)
    stores_ideal_employee_number.add_value("S5-2-1", 7)
    stores_ideal_employee_number.add_value("S5-2-2", 4)
    stores_ideal_employee_number.add_value("S5-2-3", 10)
    stores_ideal_employee_number.add_value("S5-2-4", 3)
    stores_ideal_employee_number.add_value("S5-3-1", 6)
    stores_ideal_employee_number.add_value("S5-3-2", 9)
    stores_ideal_employee_number.add_value("S5-3-3", 3)
    stores_ideal_employee_number.add_value("S5-3-4", 5)
    stores_ideal_employee_number.add_value("S5-4-1", 2)
    stores_ideal_employee_number.add_value("S5-4-2", 7)
    stores_ideal_employee_number.add_value("S5-4-3", 2)
    stores_ideal_employee_number.add_value("S5-4-4", 10)
    stores_ideal_employee_number.add_value("S5-5-1", 2)
    stores_ideal_employee_number.add_value("S5-5-2", 3)
    stores_ideal_employee_number.add_value("S5-5-3", 7)
    stores_ideal_employee_number.add_value("S5-5-4", 5)
    stores_ideal_employee_number.add_value("S5-6-1", 9)
    stores_ideal_employee_number.add_value("S5-6-2", 7)
    stores_ideal_employee_number.add_value("S5-6-3", 2)
    stores_ideal_employee_number.add_value("S5-6-4", 6)
    return stores_ideal_employee_number


def mutation(solution: list[EmployeeSchedule]):
    ideal_number = create_stores_ideal_number()
    scheduler = GeneticShiftScheduler()  # Create an instance of GeneticShiftScheduler
    result = scheduler.generate_schedule(employees=solution, stores_ideal_employee_number=ideal_number)


employeesLoaded = load_employees_from_json("employees_200.json")
sol = SolutionCreator.create_solution(employeesLoaded)
mutation(sol)
SolutionEvaluator.evaluate_fitness(sol, create_stores_ideal_number())

start_time = time.time()
gen_size = 1
for i in range(gen_size):
    sol = SolutionCreator.create_solution(employeesLoaded)
    print_solution_temp(sol)
    perform_major_checks(sol)
    score = SolutionEvaluator.evaluate_fitness(sol, StoresIdealEmployeeNumber())
    print(f'Score sol {i}: {score}')

end_time = time.time()

elapsed_time = end_time - start_time
elapsed_time_ms = (end_time - start_time) * 1000
print(f"Time taken to create a population of {gen_size}: {elapsed_time_ms:.2f} ms")
