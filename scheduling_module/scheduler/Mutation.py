import random
from copy import deepcopy

from scheduling_module.domain.Configuration import Configuration
from scheduling_module.domain.EmployeeSchedule import EmployeeSchedule
from scheduling_module.scheduler.SolutionValidator import SolutionValidator


class Mutation:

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

        # Perform mutations
        for gene in individual:
            mutate_chromosome(individual, gene, deepcopy(gene))

        return individual


def mutate_chromosome(individual: list[EmployeeSchedule], gene: EmployeeSchedule,
                      gene_copy: EmployeeSchedule):
    # Step 1: Obtain the schedule keys
    schedule_keys = list(gene_copy.schedule.keys())

    # Step 2: number of shifts to update
    nr_shifts = 1

    # Step 3: Randomly remove shifts from the schedule
    keys_to_remove = random.sample(schedule_keys, nr_shifts)
    for key in keys_to_remove:
        del gene_copy.schedule[key]

    # Step 4: Generate potential valid slots based on restrictions
    all_slots = [f"{day}-{slot}" for day in range(7) for slot in range(1, 5)]
    valid_slots = [
        slot for slot in all_slots
        if slot not in gene_copy.slot_restrictions and slot not in gene_copy.schedule
    ]

    # Step 5: Randomly select slots to refill
    refill_slots = random.sample(valid_slots, nr_shifts)

    # Step 6: Assign the main store to these slots in the schedule
    for slot in refill_slots:
        store = random.choice(gene_copy.store_ids)
        gene_copy.schedule[slot] = store

    # Step 7: Validate Change
    try_to_apply_change(individual, gene_copy, gene)


def try_to_apply_change(individual: list[EmployeeSchedule], chromosome_to_add: EmployeeSchedule,
                        chromosome_to_remove: EmployeeSchedule) -> bool:
    # Apply change
    individual.remove(chromosome_to_remove)
    individual.append(chromosome_to_add)

    # Validate Change
    if not SolutionValidator.hard_constraints_respected(individual):
        # Revert change
        individual.remove(chromosome_to_add)
        individual.append(chromosome_to_remove)
        return False

    return True
