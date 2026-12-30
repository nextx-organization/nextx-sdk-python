from typing import Literal

DeliveryNoteInfoKind = Literal['Agency', 'Internal']

DELIVERY_NOTE_INFO_KIND_VALUES: set[DeliveryNoteInfoKind] = { 'Agency', 'Internal',  }

def check_delivery_note_info_kind(value: str) -> DeliveryNoteInfoKind:
    if value in DELIVERY_NOTE_INFO_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DELIVERY_NOTE_INFO_KIND_VALUES!r}")
