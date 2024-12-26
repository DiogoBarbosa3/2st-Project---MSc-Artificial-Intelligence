import random
from typing import List

from scheduling_module.domain.Configuration import Configuration
from scheduling_module.domain.EmployeeSchedule import EmployeeSchedule
from scheduling_module.scheduler.SolutionValidator import SolutionValidator


class Crossover:
    DAYS_OF_WEEK = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]

    @staticmethod
    def crossover_individuals(
            parent1: List[EmployeeSchedule], parent2: List[EmployeeSchedule]
    ) -> List[EmployeeSchedule]:
        """
        Perform crossover between two parent individuals.

        Args:
            parent1 (list): The first parent individual.
            parent2 (list): The second parent individual.

        Returns:
            list: The offspring individual.
        """

        # Create initial values
        child = parent1.copy()
        clone1 = parent1.copy()
        clone2 = parent2.copy()

        # Define limits
        nr_crossovers = 0
        nr_tries = 0
        maximum_nr_crossovers = len(parent1) * Configuration.CROSSOVER_PERCENTAGE
        maximum_tries = len(parent1)

        # Perform Crossover
        while nr_crossovers < maximum_nr_crossovers or nr_tries == maximum_tries:
            # Select the employee
            selected_employee = randomly_select_employee(clone1)

            # Obtain the corresponding employee
            corresponding_employee = find_and_remove_employee(clone2, selected_employee)

            # Try to make the change
            if try_to_apply_change(child, corresponding_employee, selected_employee):
                nr_crossovers += 1

            # Increment tries
            nr_tries += 1

        return child


def try_to_apply_change(child: list[EmployeeSchedule], employee_to_add: EmployeeSchedule,
                        employee_to_remove: EmployeeSchedule) -> bool:
    # Apply change
    child.remove(employee_to_remove)
    child.append(employee_to_add)

    # Validate Change
    if not SolutionValidator.hard_constraints_respected(child):
        # Revert change
        child.remove(employee_to_add)
        child.append(employee_to_remove)
        return False

    return True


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
