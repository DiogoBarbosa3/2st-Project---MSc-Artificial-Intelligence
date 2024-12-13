def get_week_day_from_slot(slot: str) -> int:
    """
    Get the weekday from the slot string.

    :param slot: The slot string in the format "WEEKDAY-SLOT"
    :return: The weekday integer.
    """
    return int(slot.split("-")[0])
