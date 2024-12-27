from scheduling_module.domain.Configuration import Configuration
from scheduling_module.domain.EmployeeSchedule import EmployeeSchedule
from scheduling_module.domain.StoresIdealEmployeeNumber import StoresIdealEmployeeNumber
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


employeesLoaded = load_employees_from_json("employees_100.json")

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
