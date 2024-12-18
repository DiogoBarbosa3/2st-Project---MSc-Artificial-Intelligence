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