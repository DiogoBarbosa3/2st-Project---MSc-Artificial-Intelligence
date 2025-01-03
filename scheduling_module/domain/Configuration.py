class Configuration:
    NO_STORE_ASSIGNED = -1

    SHIFT_HOURS = 4

    MAX_SHIFTS_PER_DAY = 2

    MAX_STORES_PER_DAY = 1

    # All solutions will have this score by default
    MAXIMUM_SOLUTION_SCORE = 100.0

    # Any solution that does not respect all the hard restrictions will be evaluated with a score of 0.
    MINIMUM_SOLUTION_SCORE = 0.0

    # The number of days in a week.
    WEEK_SIZE = 7

    # Number of slots in a day.
    SLOTS_IN_DAY = 4

    # The maximum number of slots that can be assigned to an employee in a day.
    EMPLOYEE_SLOTS_PER_DAY = 2

    # The bonus applied to a solution that attends employee slot preferences.
    SLOT_PREFERENCE_PENALTY = -0.05

    # The bonus applied to a solution that attends employee store preferences.
    STORE_PREFERENCE_PENALTY = -0.05

    # The solution elements don't meet the criteria to be rewarded.
    NO_REWARD = 0.0

    # The penalty applied to a store that fails to attend the ideal number of employees by store and slot.
    STORE_EMPLOYEES_NUMBER_PENALTY = -0.05

    # No penalty applied by default
    NO_PENALTY = 0.0

    MAXIMUM_WORK_DAYS = 6

    MACHINE_LEARNING_MODULE_URL = "http://127.0.0.1:8080"

    MAXIMUM_WORK_DAYS_PER_WEEK = 6

    # Percentage of allowed crossover
    CROSSOVER_GENE_PERCENTAGE = 0.5

    # Percentage of allowed crossover
    CROSSOVER_PROBABILITY = 0.5

    # Percentage of a mutation occurring
    MUTATION_PROBABILITY = 0.1

    # Percentage of allowed mutation
    MUTATION_GENE_PERCENTAGE = 0.1

