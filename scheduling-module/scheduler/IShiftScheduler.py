from abc import ABC, abstractmethod

class IShiftScheduler(ABC):
    @abstractmethod
    def generate_schedule(self):
        """
        Generate a schedule. This method must be implemented by any class
        that inherits from this interface.
        """
        pass
