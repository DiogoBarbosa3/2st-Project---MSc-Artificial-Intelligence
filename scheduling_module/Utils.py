def get_week_day_from_slot(slot: str) -> int:
    """
    Get the weekday from the slot string.

    :param slot: The slot string in the format "WEEKDAY-SLOT"
    :return: The weekday integer.
    """
    return int(slot.split("-")[0])

def assemble_store_slot_identifier(cls, store_id: str, weekday: int, slot: int) -> str:
    return f"{store_id}-{weekday}-{slot}"