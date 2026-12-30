from typing import Literal

RecordFilterConjunction = Literal['and', 'or']

RECORD_FILTER_CONJUNCTION_VALUES: set[RecordFilterConjunction] = { 'and', 'or',  }

def check_record_filter_conjunction(value: str) -> RecordFilterConjunction:
    if value in RECORD_FILTER_CONJUNCTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RECORD_FILTER_CONJUNCTION_VALUES!r}")
