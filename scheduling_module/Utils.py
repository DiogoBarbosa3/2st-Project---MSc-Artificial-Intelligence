import datetime

def get_week_day_from_shift(slot: str) -> int:
    """
    Get the weekday from the shift string.

    :param slot: The shift string in the format "WEEKDAY-SLOT"
    :return: The weekday integer.
    """
    return int(slot.split("-")[0])

def get_slot_from_shift(slot: str) -> int:
    """
    Get the slot from the shift string.

    :param slot: The shift string in the format "WEEKDAY-SLOT"
    :return: The slot integer.
    """
    return int(slot.split("-")[1])

def assemble_store_slot_identifier(store_id: str, weekday: int, slot: int) -> str:
    return f"{store_id}-{weekday}-{slot}"


def get_week_dates_with_weekdays(year: int, week: int) -> dict:
    first_day_of_week = datetime.date(year, 1, 1)

    days_to_add = (week - 1) * 7 - first_day_of_week.weekday()
    first_day = first_day_of_week + datetime.timedelta(days=days_to_add)

    week_dates_with_weekdays = {}

    for i in range(7):
        day = first_day + datetime.timedelta(days=i)

        day_str = day.strftime('%Y-%m-%d')

        week_dates_with_weekdays[day_str] = day.weekday()

    return week_dates_with_weekdays

def get_week_first_day(year: int, week: int) -> datetime:
    first_day_of_year = datetime.date(year, 1, 1)

    days_to_add = (week - 1) * 7 - first_day_of_year.weekday()
    first_day_of_week = first_day_of_year + datetime.timedelta(days=days_to_add)

    return first_day_of_week

def employee_store_ids(store_ids: str) -> list[str]:
        return store_ids.strip().split(',')
