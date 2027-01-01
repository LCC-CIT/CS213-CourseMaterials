"""The equipment desk: what can be borrowed, and who has reserved it."""

from datetime import date
from typing import Annotated

from pydantic import Field

MAX_DAYS = 7
POLICY = f"""Equipment Desk Policy
- Anyone with a student ID can borrow equipment.
- A loan is {MAX_DAYS} days or less.
- Return batteries charged and memory cards empty.
"""

ITEMS = {
    "CAM-1": "Canon video camera",
    "CAM-2": "Sony still camera",
    "MIC-1": "wireless microphone",
    "TRI-1": "tripod",
    "PRO-1": "portable projector",
}

# item id -> list of (first day, last day, who)
reservations: dict[str, list[tuple[date, date, str]]] = {
    "CAM-1": [(date(2027, 2, 1), date(2027, 2, 5), "Ana")],
}

ItemId = Annotated[str, Field(description="An item's ID, such as CAM-1")]
Day = Annotated[date, Field(description="A date, as YYYY-MM-DD")]


def find_equipment(
    word: Annotated[str, Field(description="A word to look for, such as camera. Empty lists all.")],
) -> list[dict]:
    """Find equipment that can be borrowed, and get its item IDs."""
    return [{"id": i, "name": n} for i, n in ITEMS.items() if word.lower() in n.lower()]


def check_availability(item_id: ItemId, first_day: Day, last_day: Day) -> dict:
    """Check whether an item is free for every day from first_day to last_day."""
    if item_id not in ITEMS:
        raise ValueError(f"There's no item {item_id}. Use find_equipment to get the IDs.")
    if last_day < first_day:
        raise ValueError("last_day is before first_day.")
    for start, end, _ in reservations.get(item_id, []):
        if first_day <= end and start <= last_day:
            # Don't say who has it. The model doesn't need to know.
            return {"available": False, "reserved_from": str(start), "reserved_to": str(end)}
    return {"available": True}


def reserve(item_id: ItemId, first_day: Day, last_day: Day, name: str) -> str:
    """Reserve an item for a person. Check that it's available first."""
    if not check_availability(item_id, first_day, last_day)["available"]:
        raise ValueError(f"{item_id} is already reserved for some of those days.")
    if (last_day - first_day).days + 1 > MAX_DAYS:
        raise ValueError(f"A loan can't be longer than {MAX_DAYS} days.")
    reservations.setdefault(item_id, []).append((first_day, last_day, name))
    return f"Reserved {ITEMS[item_id]} ({item_id}) for {name}, {first_day} to {last_day}."


TOOLS = [find_equipment, check_availability, reserve]
