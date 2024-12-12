from ..domain.EmployeeSchedule import EmployeeSchedule
from ..domain.StoresIdealEmployeeNumber import StoresIdealEmployeeNumber


class ShiftSchedulerCommons:

    # Any solution that does not respect all the hard restrictions will be evaluated with a score of 0.
    INVALID_SOLUTION_SCORE = 0.0

    @staticmethod
    def create_individual(
        employees_scheduling_data: list[EmployeeSchedule],
    ) -> list[EmployeeSchedule]:
        """
        Create an individual for the population.
        An individual represents a list of employees where each employee has a schedule assigned.

        :return: employees (list): The list of employees with their schedules.
        """
        pass

    @staticmethod
    def evaluate_fitness(
        solution: list[EmployeeSchedule],
        stores_ideal_employee_number: StoresIdealEmployeeNumber,
    ) -> float:
        """
        Evaluate the fitness of a solution, according to the hard and soft restrictions.

        :param:
            solution (list): The solution to evaluate.
            stores_ideal_employee_number (StoresIdealEmployeeNumber): The ideal number of employees by store and slot.

        :return:
            float: The fitness score of the solution.
        """
        # The initial score for any solution
        solution_fitness = 0.0

        # The number of employees assigned to each slot
        employees_by_slot = {}

        for employee in solution:

            # Ensure that the employee schedule respects the defined work hours
            if len(employee.schedule) != (employee.weekly_hours // 4):
                return ShiftSchedulerCommons.INVALID_SOLUTION_SCORE

            for slot_in_day, store_id in employee.schedule.items():

                # Enforce hard store ids restrictions
                if store_id not in employee.store_ids:
                    return ShiftSchedulerCommons.INVALID_SOLUTION_SCORE

                # Enforce hard slot restrictions
                if slot_in_day in employee.slot_restrictions:
                    return ShiftSchedulerCommons.INVALID_SOLUTION_SCORE

                # Reward respected store preferences
                if (len(store_id) > 1) and (
                    len(employee.store_preferences) < len(employee.store_ids)
                ):
                    # TODO: Think about this calculation
                    solution_fitness += 0.0

                # Reward respected slot preferences
                if (employee.slot_preferences < employee.weekly_hours // 4) and (slot_in_day in employee.slot_preferences):
                    # TODO: Think about this calculation
                    solution_fitness += 0.0

                # Update the number of employees assigned to a certain slot
                if slot_in_day not in employees_by_slot:
                    employees_by_slot[slot_in_day] = 1
                else:
                    employees_by_slot[slot_in_day] += 1

            # Ensure that each slot has at least one employee and apply penalties to stores with more employees than needed

            print(employee)
        return 0

    @staticmethod
    def mutate_individual(
        individual: list[EmployeeSchedule], mutation_rate: float
    ) -> list[EmployeeSchedule]:
        """
        Mutate an individual, by changing the stores assigned to the slots of the Employee's schedule.

        Args:
            individual (list): The individual to mutate.
            mutation_rate (float): Probability of mutation for each slot.

        Returns:
            list: The mutated individual.
        """
        pass

    @staticmethod
    def crossover_individuals(
        parent1: list[EmployeeSchedule], parent2: list[EmployeeSchedule]
    ) -> list[EmployeeSchedule]:
        """
        Perform crossover between two parent individuals.

        Args:
            parent1 (list): The first parent individual.
            parent2 (list): The second parent individual.

        Returns:
            list: The offspring individual.
        """
        pass
