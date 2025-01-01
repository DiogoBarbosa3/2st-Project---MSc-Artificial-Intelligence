
from scheduling_module.domain.EmployeeSchedule import EmployeeSchedule
from scheduling_module.domain.StoresIdealEmployeeNumber import StoresIdealEmployeeNumber
from scheduling_module.scheduler.IShiftScheduler import IShiftScheduler


class GeneticShiftScheduler(IShiftScheduler):
    def generate_schedule(
        self,
        employees: list[EmployeeSchedule],
        stores_ideal_employee_number: StoresIdealEmployeeNumber,
    ) -> list[EmployeeSchedule]:
        """
        Generate the optimal schedule using a genetic algorithm.
        This method is the orchestrator of the algorithm execution.

        :param: employees (list): The list of employees to schedule shifts, each employee contains its restrictions,
        preferences, and current schedule.
        :param: stores_ideal_employee_number (StoresIdealEmployeeNumber): The ideal number of employees by store and slot.

        :return: list: The list of employees with their schedules.
        """
        pass
