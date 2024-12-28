from scheduling_module.domain.EmployeeSchedule import EmployeeSchedule
from scheduling_module.domain.StoresIdealEmployeeNumber import StoresIdealEmployeeNumber

####################################################################################################
# THIS FILE WILL BE REMOVED LATER ON. FOR NOW, IT IS USED TO SHOW THE COMMONS INTERFACE FOR THE    #
# SCHEDULER MODULE. PLEASE DO NOT DELETE IT UNTIL ALL THE METHODS ARE IMPLEMENTED IN THEIR CLASSES #
####################################################################################################

class ShiftSchedulerCommons:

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
        pass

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
