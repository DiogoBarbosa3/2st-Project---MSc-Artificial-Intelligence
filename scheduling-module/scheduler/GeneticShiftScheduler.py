from IShiftScheduler import IShiftScheduler
from ..domain.Employee import Employee


class GeneticShiftScheduler(IShiftScheduler):
    def generate_schedule(self, employees, stores_ideal_employee_number) -> list[Employee]:
        """
        Generate the optimal schedule using a genetic algorithm.
        This method is the orchestrator of the algorithm execution.

        :return:
        """
        pass
