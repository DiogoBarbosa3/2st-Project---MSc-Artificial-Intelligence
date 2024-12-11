from abc import ABC, abstractmethod
from ..domain.Employee import Employee


class IShiftScheduler(ABC):
    @abstractmethod
    def generate_schedule(self, employees, stores_ideal_employee_number) -> list[Employee]:
        """
        Generate a schedule. This method must be implemented by any class
        that inherits from this interface.
        """
        pass
