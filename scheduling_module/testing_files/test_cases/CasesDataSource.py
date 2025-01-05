from typing import List

from scheduling_module.domain.EmployeeSchedule import EmployeeSchedule


def case1_solution() -> List[EmployeeSchedule]:
    employee1 = EmployeeSchedule(1, 40, ["S1"], [], [], "S1")
    employee1.schedule = {
        "0-0": "S1",
        "0-1": "S1",
        "0-2": "S1",
        "1-0": "S1",
        "1-1": "S1",
        "3-1": "S1",
        "3-2": "S1",
        "4-1": "S1",
        "4-2": "S1",
        "5-0": "S1",
    }
    employee2 = EmployeeSchedule(2, 40, ["S1"], [], [], "S1")
    employee2.schedule = {
        "1-2": "S1",
        "1-3": "S1",
        "2-0": "S1",
        "2-1": "S1",
        "3-0": "S1",
        "4-0": "S1",
        "5-1": "S1",
        "5-2": "S1",
        "6-0": "S1",
        "6-1": "S1",
    }
    employee3 = EmployeeSchedule(3, 32, ["S1"], [], [], "S1")
    employee3.schedule = {
        "1-3": "S1",
        "2-2": "S1",
        "2-3": "S1",
        "3-3": "S1",
        "4-3": "S1",
        "5-3": "S1",
        "6-2": "S1",
        "6-3": "S1",
    }

    return [employee1, employee2, employee3]


def case2_solution() -> List[EmployeeSchedule]:
    employee1 = EmployeeSchedule(1, 40, ["S1"], [], [], "S1")
    employee1.schedule = {
        "0-0": "S1",
        "0-1": "S1",
        "1-0": "S1",
        "1-1": "S1",
        "2-0": "S1",
        "2-1": "S1",
        "3-1": "S1",
        "3-2": "S1",
        "4-1": "S1",
        "4-2": "S1",
        "5-0": "S1",
    }
    employee2 = EmployeeSchedule(2, 36, ["S1"], [], [], "S1")
    employee2.schedule = {
        "0-2": "S1",
        "1-2": "S1",
        "1-3": "S1",
        "3-0": "S1",
        "4-0": "S1",
        "5-1": "S1",
        "5-2": "S1",
        "6-0": "S1",
        "6-1": "S1",
    }
    employee3 = EmployeeSchedule(3, 32, ["S1"], [], [], "S1")
    employee3.schedule = {
        "1-3": "S1",
        "2-2": "S1",
        "2-3": "S1",
        "3-3": "S1",
        "4-3": "S1",
        "5-3": "S1",
        "6-2": "S1",
        "6-3": "S1",
    }

    return [employee1, employee2, employee3]


def case3_solution() -> List[EmployeeSchedule]:
    employee1 = EmployeeSchedule(1, 40, ["S1"], [], [], "S1")
    employee1.schedule = {
        "0-0": "S1",
        "1-0": "S1",
        "1-1": "S1",
        "2-0": "S1",
        "2-1": "S1",
        "3-1": "S1",
        "3-2": "S1",
        "4-2": "S1",
        "5-1": "S1",
    }
    employee2 = EmployeeSchedule(2, 40, ["S1"], [], [], "S1")
    employee2.schedule = {
        "0-2": "S1",
        "1-2": "S1",
        "1-3": "S1",
        "3-0": "S1",
        "4-1": "S1",
        "4-0": "S1",
        "5-0": "S1",
        "5-2": "S1",
        "6-0": "S1",
        "6-1": "S1",
    }
    employee3 = EmployeeSchedule(3, 36, ["S1"], [], [], "S1")
    employee3.schedule = {
        "0-1": "S1",
        "1-3": "S1",
        "2-2": "S1",
        "2-3": "S1",
        "3-3": "S1",
        "4-3": "S1",
        "5-3": "S1",
        "6-2": "S1",
        "6-3": "S1",
    }

    return [employee1, employee2, employee3]


def case4_solution() -> List[EmployeeSchedule]:
    employee1 = EmployeeSchedule(1, 36, ["S1"], ["0-0"], [], "S1")
    employee1.schedule = {
        "0-0": "S1",
        "1-0": "S1",
        "1-1": "S1",
        "2-0": "S1",
        "2-1": "S1",
        "3-1": "S1",
        "3-2": "S1",
        "4-2": "S1",
        "5-1": "S1",
    }
    employee2 = EmployeeSchedule(2, 40, ["S1"], [], [], "S1")
    employee2.schedule = {
        "0-2": "S1",
        "1-2": "S1",
        "1-3": "S1",
        "3-0": "S1",
        "4-1": "S1",
        "4-0": "S1",
        "5-0": "S1",
        "5-2": "S1",
        "6-0": "S1",
        "6-1": "S1",
    }
    employee3 = EmployeeSchedule(3, 32, ["S1"], [], [], "S1")
    employee3.schedule = {
        "0-1": "S1",
        "2-2": "S1",
        "2-3": "S1",
        "3-3": "S1",
        "4-3": "S1",
        "5-3": "S1",
        "6-2": "S1",
        "6-3": "S1",
    }

    return [employee1, employee2, employee3]


def case5_solution() -> List[EmployeeSchedule]:
    employee1 = EmployeeSchedule(1, 40, ["S1", "S2"], [], [], "S1")
    employee1.schedule = {
        "0-0": "S1",
        "0-1": "S2",
        "1-0": "S1",
        "1-1": "S1",
        "2-0": "S1",
        "2-1": "S1",
        "3-1": "S1",
        "3-2": "S1",
        "4-2": "S1",
        "5-1": "S1",
    }
    employee2 = EmployeeSchedule(2, 40, ["S1"], [], [], "S1")
    employee2.schedule = {
        "0-2": "S1",
        "1-2": "S1",
        "1-3": "S1",
        "3-0": "S1",
        "4-1": "S1",
        "4-0": "S1",
        "5-0": "S1",
        "5-2": "S1",
        "6-0": "S1",
        "6-1": "S1",
    }
    employee3 = EmployeeSchedule(3, 36, ["S1"], [], [], "S1")
    employee3.schedule = {
        "0-1": "S1",
        "1-3": "S1",
        "2-2": "S1",
        "2-3": "S1",
        "3-3": "S1",
        "4-3": "S1",
        "5-3": "S1",
        "6-2": "S1",
        "6-3": "S1",
    }
    employee4 = EmployeeSchedule(4, 40, ["S2"], [], [], "S2")
    employee4.schedule = {
        "0-2": "S2",
        "1-2": "S2",
        "1-3": "S2",
        "3-0": "S2",
        "4-1": "S2",
        "4-0": "S2",
        "5-0": "S2",
        "5-2": "S2",
        "6-0": "S2",
        "6-1": "S2",
    }
    employee5 = EmployeeSchedule(5, 36, ["S2"], [], [], "S2")
    employee5.schedule = {
        "0-0": "S2",
        "1-3": "S2",
        "2-2": "S2",
        "2-3": "S2",
        "3-3": "S2",
        "4-3": "S2",
        "5-3": "S2",
        "6-2": "S2",
        "6-3": "S2",
    }
    employee6 = EmployeeSchedule(6, 32, ["S2"], [], [], "S2")
    employee6.schedule = {
        "1-0": "S2",
        "1-1": "S2",
        "2-0": "S2",
        "2-1": "S2",
        "3-1": "S2",
        "3-2": "S2",
        "4-2": "S2",
        "5-1": "S2",
    }

    return [employee1, employee2, employee3, employee4, employee5, employee6]


def case6_solution() -> List[EmployeeSchedule]:
    employee1 = EmployeeSchedule(1, 40, ["S1"], [], [], "S1")
    employee1.schedule = {
        "0-0": "S1",
        "1-0": "S1",
        "1-1": "S1",
        "2-0": "S1",
        "2-1": "S1",
        "3-1": "S1",
        "3-2": "S1",
        "4-2": "S1",
        "5-1": "S1",
        "6-2": "S1",
    }
    employee2 = EmployeeSchedule(2, 40, ["S1"], [], [], "S1")
    employee2.schedule = {
        "0-2": "S1",
        "1-2": "S1",
        "1-3": "S1",
        "3-0": "S1",
        "4-1": "S1",
        "4-0": "S1",
        "5-0": "S1",
        "5-2": "S1",
        "6-0": "S1",
        "6-1": "S1",
    }
    employee3 = EmployeeSchedule(3, 32, ["S1"], [], [], "S1")
    employee3.schedule = {
        "0-1": "S1",
        "2-2": "S1",
        "2-3": "S1",
        "3-3": "S1",
        "4-3": "S1",
        "5-3": "S1",
        "6-2": "S1",
        "6-3": "S1",
    }

    return [employee1, employee2, employee3]


def case7_solution() -> List[EmployeeSchedule]:
    employee1 = EmployeeSchedule(1, 36, ["S1"], [], [], "S1")
    employee1.schedule = {
        "0-0": "S1",
        "1-0": "S1",
        "1-1": "S1",
        "2-0": "S1",
        "2-1": "S1",
        "3-1": "S1",
        "3-2": "S1",
        "4-2": "S1",
        "5-1": "S1",
    }
    employee2 = EmployeeSchedule(2, 40, ["S1"], [], [], "S1")
    employee2.schedule = {
        "0-2": "S1",
        "1-2": "S1",
        "1-3": "S1",
        "3-0": "S1",
        "4-1": "S1",
        "4-0": "S1",
        "5-0": "S1",
        "5-2": "S1",
        "6-0": "S1",
        "6-1": "S1",
    }
    employee3 = EmployeeSchedule(3, 32, ["S1"], [], [], "S1")
    employee3.schedule = {
        "0-1": "S1",
        "2-2": "S1",
        "2-3": "S1",
        "3-3": "S1",
        "4-3": "S1",
        "5-3": "S1",
        "6-2": "S1",
        "6-3": "S1",
    }

    return [employee1, employee2, employee3]


def case8_solution() -> List[EmployeeSchedule]:
    employee1 = EmployeeSchedule(1, 36, ["S1"], [], [], "S1")
    employee1.schedule = {
        "0-1": "S2",
        "1-0": "S1",
        "1-1": "S1",
        "2-0": "S1",
        "2-1": "S1",
        "3-1": "S1",
        "3-2": "S1",
        "4-2": "S1",
        "5-1": "S1",
    }
    employee2 = EmployeeSchedule(2, 44, ["S1"], [], [], "S1")
    employee2.schedule = {
        "0-0": "S1",
        "0-2": "S1",
        "1-2": "S1",
        "1-3": "S1",
        "3-0": "S1",
        "4-1": "S1",
        "4-0": "S1",
        "5-0": "S1",
        "5-2": "S1",
        "6-0": "S1",
        "6-1": "S1",
    }
    employee3 = EmployeeSchedule(3, 36, ["S1"], [], [], "S1")
    employee3.schedule = {
        "0-1": "S1",
        "1-3": "S1",
        "2-2": "S1",
        "2-3": "S1",
        "3-3": "S1",
        "4-3": "S1",
        "5-3": "S1",
        "6-2": "S1",
        "6-3": "S1",
    }
    employee4 = EmployeeSchedule(4, 40, ["S2"], [], [], "S2")
    employee4.schedule = {
        "0-2": "S2",
        "1-2": "S2",
        "1-3": "S2",
        "3-0": "S2",
        "4-1": "S2",
        "4-0": "S2",
        "5-0": "S2",
        "5-2": "S2",
        "6-0": "S2",
        "6-1": "S2",
    }
    employee5 = EmployeeSchedule(5, 36, ["S2"], [], [], "S2")
    employee5.schedule = {
        "0-0": "S2",
        "1-3": "S2",
        "2-2": "S2",
        "2-3": "S2",
        "3-3": "S2",
        "4-3": "S2",
        "5-3": "S2",
        "6-2": "S2",
        "6-3": "S2",
    }
    employee6 = EmployeeSchedule(6, 32, ["S2"], [], [], "S2")
    employee6.schedule = {
        "1-0": "S2",
        "1-1": "S2",
        "2-0": "S2",
        "2-1": "S2",
        "3-1": "S2",
        "3-2": "S2",
        "4-2": "S2",
        "5-1": "S2",
    }

    return [employee1, employee2, employee3, employee4, employee5, employee6]


def case9_solution() -> List[EmployeeSchedule]:
    employee1 = EmployeeSchedule(1, 36, ["S1"], [], [], "S1")
    employee1.schedule = {
        "0-0": "S1",
        "0-1": "S1",
        "1-0": "S1",
        "1-1": "S1",
        "3-1": "S1",
        "3-2": "S1",
        "4-1": "S1",
        "4-2": "S1",
        "5-0": "S1",
    }
    employee2 = EmployeeSchedule(2, 40, ["S1"], [], [], "S1")
    employee2.schedule = {
        "1-3": "S1",
        "1-4": "S1",
        "2-0": "S1",
        "2-1": "S1",
        "3-0": "S1",
        "4-0": "S1",
        "5-1": "S1",
        "5-2": "S1",
        "6-0": "S1",
        "6-1": "S1",
    }
    employee3 = EmployeeSchedule(3, 36, ["S1"], [], [], "S1")
    employee3.schedule = {
        "0-2": "S1",
        "0-3": "S1",
        "2-2": "S1",
        "2-3": "S1",
        "3-3": "S1",
        "4-3": "S1",
        "5-3": "S1",
        "6-2": "S1",
        "6-3": "S1",
    }

    return [employee1, employee2, employee3]

