from scheduling_module.domain.Configuration import Configuration


class EmployeesByItems:
    """
    For a one-hour period:
    Sales Over Traffic = 8.5€
    Footfall = 420
    Mean Item Value = 40€
    Number of Employees = 12

    SOT * Footfall = Total Sales Value
    Total Sales Value / Mean Item Value = Total Transacted Items
    Total Transacted Items * 4 = Total Transacted Items in Slot
    Items By Employee = Total Transacted Items in Slot / Number of Employees

    Total Sales Value = 3570€
    Total Transacted Items = 89
    Total Transacted Items in Slot = 356
    Items By Employee = 30
    """
    employees_by_items = [
        (0, 30, 2),
        (31, 60, 3),
        (61, 90, 4),
        (91, 120, 5),
        (121, 150, 6),
        (151, 180, 7),
        (181, 210, 8),
        (211, 240, 9),
        (241, 270, 10),
        (271, 300, 11),
        (301, 330, 12),
        (331, 360, 13),
        (361, 390, 14),
        (391, 420, 15),
        (421, 450, 16),
        (451, 480, 17),
        (481, 1000, 18)
    ]

    @staticmethod
    def get_employees_number_by_items_number(number_items: int):
        if number_items < 0:
            return Configuration.MINIMUM_EMPLOYEE_NUMBER

        for interval in EmployeesByItems.employees_by_items:
            if interval[0] <= number_items <= interval[1]:
                return interval[2]

        return Configuration.MAXIMUM_EMPLOYEE_NUMBER
