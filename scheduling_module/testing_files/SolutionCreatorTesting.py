from scheduling_module.domain.EmployeeSchedule import EmployeeSchedule
from scheduling_module.scheduler.SolutionCreator import SolutionCreator

employeesT = [
    EmployeeSchedule(
        employee_id=1,
        weekly_hours=40,
        store_ids=["S1", "S2"],
        slot_restrictions=["0-1", "2-3"],  # Cannot work Monday morning and Wednesday afternoon
        slot_preferences=["3-1", "4-2"],  # Prefers Thursday afternoon and Friday morning
        store_preferences=["S1", "S2"]  # Prefers Store S1, then Store S2
    ),
    EmployeeSchedule(
        employee_id=2,
        weekly_hours=20,
        store_ids=["S2"],
        slot_restrictions=["1-2"],  # Cannot work Tuesday afternoon
        slot_preferences=["0-0", "3-0"],  # Prefers Monday early morning and Thursday early morning
        store_preferences=["S2"]  # Prefers Store S2
    ),
    EmployeeSchedule(
        employee_id=3,
        weekly_hours=28,
        store_ids=["S1"],
        slot_restrictions=[],  # No restrictions
        slot_preferences=["4-1"],  # Prefers Friday afternoon
        store_preferences=[]
    ),
    EmployeeSchedule(
        employee_id=4,
        weekly_hours=20,
        store_ids=["S1"],
        slot_restrictions=["0-2"],  # Cannot work Monday afternoon
        slot_preferences=["0-3"],  # Prefers Monday evening
        store_preferences=["S1"]  # Prefers Store S1
    ),
    # New employees to ensure coverage
    EmployeeSchedule(
        employee_id=5,
        weekly_hours=40,
        store_ids=["S1", "S2"],
        slot_restrictions=["1-0"],  # Cannot work Tuesday early morning
        slot_preferences=["2-1", "4-0"],  # Prefers Wednesday afternoon and Friday early morning
        store_preferences=["S1", "S2"]  # Prefers Store S1, then Store S2
    ),
    EmployeeSchedule(
        employee_id=6,
        weekly_hours=40,
        store_ids=["S2"],
        slot_restrictions=["0-1", "2-0"],  # Cannot work Monday morning and Wednesday early morning
        slot_preferences=["3-1", "4-2"],  # Prefers Thursday afternoon and Friday morning
        store_preferences=["S2"]  # Prefers Store S2
    ),
    EmployeeSchedule(
        employee_id=7,
        weekly_hours=40,
        store_ids=["S1", "S2"],
        slot_restrictions=["3-3"],  # Cannot work Thursday evening
        slot_preferences=["0-0", "4-1"],  # Prefers Monday morning and Friday afternoon
        store_preferences=["S1", "S2"]  # Prefers Store S1, then Store S2
    ),
    EmployeeSchedule(
        employee_id=8,
        weekly_hours=40,
        store_ids=["S1"],
        slot_restrictions=["1-3"],  # Cannot work Tuesday evening
        slot_preferences=["2-2", "3-0"],  # Prefers Wednesday morning and Thursday early morning
        store_preferences=["S1"]  # Prefers Store S1
    ),
    EmployeeSchedule(
        employee_id=9,
        weekly_hours=20,
        store_ids=["S2"],
        slot_restrictions=["2-2"],  # Cannot work Wednesday morning
        slot_preferences=["3-0", "4-3"],  # Prefers Thursday early morning and Friday evening
        store_preferences=["S2"]  # Prefers Store S2
    ),
    EmployeeSchedule(
        employee_id=10,
        weekly_hours=20,
        store_ids=["S1"],
        slot_restrictions=["3-2"],  # Cannot work Thursday afternoon
        slot_preferences=["0-2", "4-0"],  # Prefers Monday afternoon and Friday early morning
        store_preferences=["S1"]  # Prefers Store S1
    ),
    EmployeeSchedule(
        employee_id=11,
        weekly_hours=28,
        store_ids=["S2"],
        slot_restrictions=[],  # No restrictions
        slot_preferences=["1-0", "4-2"],  # Prefers Tuesday early morning and Friday morning
        store_preferences=["S2"]  # Prefers Store S2
    ),
    EmployeeSchedule(
        employee_id=12,
        weekly_hours=28,
        store_ids=["S1", "S2"],
        slot_restrictions=[],  # No restrictions
        slot_preferences=["0-1", "2-3"],  # Prefers Monday morning and Wednesday afternoon
        store_preferences=["S1", "S2"]  # Prefers Store S1, then Store S2
    ),
    EmployeeSchedule(
        employee_id=13,
        weekly_hours=28,
        store_ids=["S1"],
        slot_restrictions=[],  # No restrictions
        slot_preferences=["3-1", "4-0"],  # Prefers Thursday afternoon and Friday early morning
        store_preferences=["S1"]  # Prefers Store S1
    ),
    EmployeeSchedule(
        employee_id=14,
        weekly_hours=20,
        store_ids=["S1", "S2"],
        slot_restrictions=["0-3"],  # Cannot work Monday evening
        slot_preferences=["1-0", "4-2"],  # Prefers Tuesday early morning and Friday morning
        store_preferences=["S1", "S2"]  # Prefers Store S1, then Store S2
    ),
    EmployeeSchedule(
        employee_id=15,
        weekly_hours=20,
        store_ids=["S2"],
        slot_restrictions=["2-0"],  # Cannot work Wednesday early morning
        slot_preferences=["3-3", "4-1"],  # Prefers Thursday evening and Friday afternoon
        store_preferences=["S2"]  # Prefers Store S2
    ),
    EmployeeSchedule(
        employee_id=16,
        weekly_hours=40,
        store_ids=["S1"],
        slot_restrictions=["0-0"],  # Cannot work Monday early morning
        slot_preferences=["1-2", "3-0"],  # Prefers Tuesday afternoon and Thursday early morning
        store_preferences=["S1"]  # Prefers Store S1
    )
]
# Create a possible solution for the scheduling problem

sol1 = SolutionCreator.create_solution(employeesT)
sol2 = SolutionCreator.create_solution(employeesT)
sol3 = SolutionCreator.create_solution(employeesT)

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
        if store_id == "S1":  # You can modify this condition to print for other stores or all stores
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
        if shifts > employee.MAX_SHIFTS_PER_DAY:
            return True

def works_in_non_assignable_store(employee):
    for key in employee.schedule.keys():
        if employee.schedule[key] not in employee.store_ids:
            return True

def perform_major_checks(solution: list[EmployeeSchedule]):
    for employee in solution:
        if not employee.has_enough_week_shifts():
            print(f"\033[91mEmployee {employee} \n does not have enough shifts assigned \n\033[0m")
        if has_more_than_max_shifts_in_any_day(employee):
            print(
                f"\033[91mEmployee {employee} \n has more than {employee.MAX_SHIFTS_PER_DAY} shifts in a day \n\033[0m")
        if works_in_non_assignable_store(employee):
            print(f"\033[91mEmployee {employee} \n works in a non-assignable store \n\033[0m")


#process_solution(sol1)
#perform_major_checks(sol1)

#process_solution(sol2)
#perform_major_checks(sol2)

#process_solution(sol3)
#perform_major_checks(sol3)
