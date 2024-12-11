from ..domain.Employee import Employee

class ShiftSchedulerCommons:
    @staticmethod
    def create_individual() -> list[Employee]:
        """
        Create an individual for the population.
        An individual represents a list of employees where each employee has a schedule assigned.

        Returns:
            list: The list of employees with their schedules.
        """
        pass

    @staticmethod
    def evaluate_fitness(individual) -> float:
        """
        Evaluate the fitness of an individual.

        Args:
            individual (list): The individual to evaluate.

        Returns:
            float: The fitness score of the individual.
        """
        pass

    @staticmethod
    def mutate_individual(individual, mutation_rate) -> list[Employee]:
        """
        Mutate an individual, by changing the stores assigned to the slots of the Employee's schedule.

        mutation_rate (float): Probability of mutation for each slot.

        Returns:
            list: The mutated individual.
        """
        pass

    @staticmethod
    def crossover_individuals(parent1, parent2) -> list[Employee]:
        """
        Perform crossover between two parent individuals.

        Args:
            parent1 (list): The first parent individual.
            parent2 (list): The second parent individual.

        Returns:
            list: The offspring individual.
        """
        pass
