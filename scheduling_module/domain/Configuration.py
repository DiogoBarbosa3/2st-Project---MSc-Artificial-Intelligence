import os
from dotenv import load_dotenv

class Configuration:
    load_dotenv()

    HOST = os.getenv("HOST")

    PORT = os.getenv("PORT")

    MACHINE_LEARNING_MODULE_URL = os.getenv("MACHINE_LEARNING_MODULE_URL")

    @staticmethod
    def load_config():
        if not Configuration.HOST:
            raise EnvironmentError("HOST environment variable not set.")
        if not Configuration.PORT:
            raise EnvironmentError("PORT environment variable not set.")
        if not Configuration.MACHINE_LEARNING_MODULE_URL:
            raise ValueError("MACHINE_LEARNING_MODULE_URL environment variable not set.")

    NO_STORE_ASSIGNED = -1

    SHIFT_HOURS = 4

    MAX_SHIFTS_PER_DAY = 2

    MAX_STORES_PER_DAY = 1

    MAXIMUM_SOLUTION_SCORE = 100.0

    MINIMUM_SOLUTION_SCORE = 0.0

    WEEK_SIZE = 7

    SLOTS_IN_DAY = 4

    EMPLOYEE_SLOTS_PER_DAY = 2

    SLOT_PREFERENCE_PENALTY = -0.05

    STORE_PREFERENCE_PENALTY = -0.05

    NO_REWARD = 0.0

    STORE_EMPLOYEES_NUMBER_PENALTY = -0.05

    NON_CONSECUTIVE_SHIFTS_PENALTY = -0.05

    NO_PENALTY = 0.0

    MAXIMUM_WORK_DAYS = 6

    MAXIMUM_WORK_DAYS_PER_WEEK = 6

    CROSSOVER_GENE_PERCENTAGE = 0.5

    CROSSOVER_PROBABILITY = 0.5

    MUTATION_PROBABILITY = 0.1

    MUTATION_GENE_PERCENTAGE = 0.1

    MINIMUM_EMPLOYEE_NUMBER = 1

    MAXIMUM_EMPLOYEE_NUMBER = 15

    DEFAULT_CSV_SEPARATOR = ';'

    FAILED_PREDICTION_ITEMS_NUMBER = 0
