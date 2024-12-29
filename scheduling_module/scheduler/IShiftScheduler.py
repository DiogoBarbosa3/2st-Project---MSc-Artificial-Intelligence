from abc import ABC, abstractmethod
from typing import List
from ..domain.EmployeeSchedule import EmployeeSchedule
from ..domain.StoresIdealEmployeeNumber import StoresIdealEmployeeNumber


class IShiftScheduler(ABC):
    @abstractmethod
    def generate_schedule(
        self,
        employees: List[EmployeeSchedule],
        stores_ideal_employee_number: StoresIdealEmployeeNumber,
    ) -> List[EmployeeSchedule]:
        """
        Generate a schedule for all employees' shifts.
        This method must be implemented by any class that implements this interface.

        :param: employees (list): The list of employees to schedule shifts. Each employee contains its restrictions,
        preferences, and current schedule.
        :param: stores_ideal_employee_number (StoresIdealEmployeeNumber): The ideal number of employees by store and slot.

        :return: list: The list of employees with their schedules.
        """
        pass
