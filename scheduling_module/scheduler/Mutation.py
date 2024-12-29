import random
from copy import deepcopy
from scheduling_module.domain.EmployeeSchedule import EmployeeSchedule
from scheduling_module.scheduler.SolutionValidator import SolutionValidator


class Mutation:

    @staticmethod
    def mutate_individual(
            individual
    ):
        """
        Mutate an individual, by changing the stores assigned to the slots of the Employee's schedule.

        Args:
            individual (Schedule): The individual to mutate.

        Returns:
            list: The mutated individual.
        """

        for gene in individual:
            mutate_chromosome(individual, gene, deepcopy(gene))

        return individual,


def mutate_chromosome(individual, gene: EmployeeSchedule,
                      gene_copy: EmployeeSchedule):
    schedule_keys = list(gene_copy.schedule.keys())

    nr_shifts = 1

    # Randomly remove shifts from the schedule
    keys_to_remove = random.sample(schedule_keys, nr_shifts)
    for key in keys_to_remove:
        del gene_copy.schedule[key]

    # Select valid slots based on restrictions
    all_slots = [f"{day}-{slot}" for day in range(7) for slot in range(1, 5)]
    valid_slots = [
        slot for slot in all_slots
        if slot not in gene_copy.slot_restrictions and slot not in gene_copy.schedule
    ]

    # Randomly select slots to refill
    refill_slots = random.sample(valid_slots, nr_shifts)

    for slot in refill_slots:
        store = random.choice(gene_copy.store_ids)
        gene_copy.schedule[slot] = store

    try_to_swap_schedule(individual, gene_copy, gene)


def try_to_swap_schedule(individual: list[EmployeeSchedule], chromosome_to_add: EmployeeSchedule,
                         chromosome_to_remove: EmployeeSchedule) -> bool:
    swap(individual, chromosome_to_add, chromosome_to_remove)

    # Validate Change
    if not SolutionValidator.hard_constraints_respected(individual):
        swap(individual, chromosome_to_remove, chromosome_to_add)

        return False

    return True


def swap(child: list[EmployeeSchedule], employee_to_add: EmployeeSchedule,
         employee_to_remove: EmployeeSchedule):
    child.remove(employee_to_remove)
    child.append(employee_to_add)
