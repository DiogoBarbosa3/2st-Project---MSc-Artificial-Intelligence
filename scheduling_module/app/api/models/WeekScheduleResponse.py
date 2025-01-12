from dataclasses import dataclass


@dataclass
class ScheduleBySlot:
    slot: str
    employees_id: list[str]

@dataclass
class ScheduleByDay:
    day: str
    slots: list[ScheduleBySlot]

@dataclass
class ScheduleByStore:
    store_id: str
    days: list[ScheduleByDay]

@dataclass
class WeekScheduleResponse:
    solution_fitness: float
    schedules: list[ScheduleByStore]
