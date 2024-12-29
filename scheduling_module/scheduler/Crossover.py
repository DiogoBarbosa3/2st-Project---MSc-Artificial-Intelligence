import random
from copy import deepcopy
from typing import List, Tuple

from scheduling_module.domain.Configuration import Configuration
from scheduling_module.domain.EmployeeSchedule import EmployeeSchedule
from scheduling_module.scheduler.SolutionValidator import SolutionValidator


class Crossover:

    @staticmethod
    def crossover_individuals(
            parent1: List[EmployeeSchedule], parent2: List[EmployeeSchedule]
    ):
        """
        Perform crossover between two parent individuals.

        Args:
            parent1 (list): The first parent individual.
            parent2 (list): The second parent individual.

        Returns:
            Tuple[Schedule, Schedule]: The offspring schedules.
        """

        if not parent1 or not parent2:  # Check if either schedule is empty
            raise ValueError("Both parent schedules must contain employees for crossover.")

        child1 = deepcopy(parent1)
        child2 = deepcopy(parent2)
        clone1 = deepcopy(parent1)
        clone2 = deepcopy(parent2)

        nr_crossovers = 0
        nr_tries = 0
        maximum_nr_crossovers = len(parent1) * Configuration.CROSSOVER_GENE_PERCENTAGE
        maximum_tries = len(parent1)

        # Perform Crossover
        while nr_crossovers < maximum_nr_crossovers and nr_tries != maximum_tries:
            selected_employee = randomly_select_employee(clone1)

            corresponding_employee = find_and_remove_employee(clone2, selected_employee)

            # Try to make the change
            if try_to_swap_schedule(child1, child2, corresponding_employee, selected_employee):
                nr_crossovers += 1

            nr_tries += 1

        return child1, child2


def try_to_swap_schedule(child1: list[EmployeeSchedule], child2: list[EmployeeSchedule],
                         child2_employee: EmployeeSchedule, child1_employee: EmployeeSchedule) -> bool:
    # Apply change
    swap(child1, child2_employee, child1_employee)
    swap(child2, child1_employee, child2_employee)

    # Validate Change
    if (not SolutionValidator.hard_constraints_respected(child1) or
            SolutionValidator.hard_constraints_respected(child2)):
        # Revert change
        swap(child1, child1_employee, child2_employee)
        swap(child2, child2_employee, child1_employee)
        return False

    return True


def swap(child: list[EmployeeSchedule], employee_to_add: EmployeeSchedule,
         employee_to_remove: EmployeeSchedule):
    child.remove(employee_to_remove)
    child.append(employee_to_add)


def find_and_remove_employee(parent, selected_employee):
    """
    Finds an employee in the list, removes it, and returns the employee.
    Throws an exception if the employee is not found.

    Args:
        parent (list): List of employees.
        selected_employee (EmployeeSchedule): Employee to find.

    Returns:
        EmployeeSchedule: The found employee.

    Raises:
        ValueError: If the employee is not found in the list.
    """
    # Find employee
    for i, employee in enumerate(parent):
        if employee.employee_id == selected_employee.employee_id:
            return parent.pop(i)  # Remove the employee from the list and return it

    raise ValueError(f"Employee with ID {selected_employee.employee_id} not found.")


def randomly_select_employee(employees: List[EmployeeSchedule]) -> EmployeeSchedule:
    """
    Randomly selects an employee from a list and removes them from the list.

    Args:
        employees (list): List of employees.

    Returns:
        EmployeeSchedule: A single employee.
    """
    if not employees:
        raise ValueError("The employee list is empty. Cannot select an employee.")

    # Randomly selected an employee
    selected_employee = random.choice(employees)
    employees.remove(selected_employee)
    return selected_employee
