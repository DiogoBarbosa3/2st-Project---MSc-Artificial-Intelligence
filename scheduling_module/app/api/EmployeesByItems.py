from scheduling_module.domain.Configuration import Configuration


class EmployeesByItems:
    employees_by_items = [
        (0, 50, 1),
        (51, 100, 2),
        (101, 150, 3),
        (151, 200, 4),
        (201, 250, 4),
        (251, 300, 5),
        (301, 350, 5),
        (351, 400, 6),
        (401, 450, 7),
        (451, 500, 8),
        (501, 550, 9),
        (551, 600, 9),
        (601, 650, 10),
        (651, 700, 11),
        (701, 750, 12),
        (751, 800, 12),
        (801, 850, 13),
        (851, 900, 14),
        (901, 950, 14),
        (951, 1000, 15)
    ]

    @staticmethod
    def get_employees_number_by_items_number(number_items: int):
        if number_items < 0:
            return Configuration.MINIMUM_EMPLOYEE_NUMBER

        for interval in EmployeesByItems.employees_by_items:
            if interval[0] <= number_items <= interval[1]:
                return interval[2]

        return Configuration.MAXIMUM_EMPLOYEE_NUMBER
