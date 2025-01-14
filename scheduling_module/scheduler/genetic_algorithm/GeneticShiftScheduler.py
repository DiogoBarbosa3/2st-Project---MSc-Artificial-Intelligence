from typing import List

from deap import base, creator, tools, algorithms
from scheduling_module.domain.Configuration import Configuration
from scheduling_module.domain.EmployeeSchedule import EmployeeSchedule
from scheduling_module.domain.StoresIdealEmployeeNumber import StoresIdealEmployeeNumber
from scheduling_module.scheduler.IShiftScheduler import IShiftScheduler
from scheduling_module.scheduler.genetic_algorithm.Crossover import Crossover
from scheduling_module.scheduler.genetic_algorithm.Mutation import Mutation
from scheduling_module.scheduler.SolutionCreator import SolutionCreator
from scheduling_module.scheduler.SolutionEvaluator import SolutionEvaluator


class GeneticShiftScheduler(IShiftScheduler):
    def generate_schedule(
            self,
            employees: list[EmployeeSchedule],
            stores_ideal_employee_number: StoresIdealEmployeeNumber,
    ) -> list[EmployeeSchedule]:
        """
        Generate the optimal schedule using a genetic algorithm.
        This method is the orchestrator of the algorithm execution.

        :param employees: The list of employees to schedule shifts.
        :param stores_ideal_employee_number: The ideal number of employees by store and slot.
        :return: The list of employees with their schedules.
        """
        # 1. Define DEAP Fitness and Individual
        # Defines how the fitness is measures - maximizing problem
        creator.create("FitnessMax", base.Fitness, weights=(1.0,))
        # Defines the individual - attributes to it a fitness attribute
        creator.create("Individual", list, fitness=creator.FitnessMax)

        # 2. Initialize Toolbox - allows to define the functions
        toolbox = base.Toolbox()

        # Register the individual creation functions
        toolbox.register(
            "create_individual", SolutionCreator.create_solution, employees_scheduling_data=employees
        )

        # Wrap the result of the function, which creates a Schedule, into creator.Individual
        toolbox.register("individual", tools.initIterate, creator.Individual, toolbox.create_individual)

        # Define how the population should look like - list of creator.Individual
        toolbox.register("population", tools.initRepeat, list, toolbox.individual)

        # Register the fitness evaluation function
        def evaluate(individual: List[EmployeeSchedule]) -> tuple[float]:
            solution_evaluator = SolutionEvaluator()
            return solution_evaluator.evaluate_fitness(individual, stores_ideal_employee_number)

        toolbox.register("evaluate", evaluate)

        # Register mutation and crossover functions
        toolbox.register("mutate", Mutation.mutate_individual)
        toolbox.register("mate", Crossover.crossover_individuals)

        # Register the selection function
        toolbox.register("select", tools.selTournament, tournsize=3)

        # 3. Create the Population
        population = toolbox.population(n=100)

        offspring = [toolbox.clone(ind) for ind in population]

        # Apply crossover and mutation on the offspring
        for i in range(1, len(offspring), 2):
            var1, var2 = offspring[2 - 1], offspring[0]
            var3 = var1.fitness
            var4 = var1.fitness.values
            print()

        # 4. Run the Genetic Algorithm
        cxpb = Configuration.CROSSOVER_PROBABILITY
        mutpb = Configuration.MUTATION_PROBABILITY
        ngen = 100
        result = algorithms.eaSimple(
            population, toolbox, cxpb=cxpb, mutpb=mutpb, ngen=ngen, verbose=True
        )

        # 5. Extract the Best Individual
        best_individual = tools.selBest(population, k=1)[0]
        print(best_individual)

        # 6. Return the Schedule
        return best_individual
