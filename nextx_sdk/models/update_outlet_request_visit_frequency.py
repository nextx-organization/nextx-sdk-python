from typing import Literal

UpdateOutletRequestVisitFrequency = Literal['Biweekly', 'Daily', 'Monthly', 'Weekly']

UPDATE_OUTLET_REQUEST_VISIT_FREQUENCY_VALUES: set[UpdateOutletRequestVisitFrequency] = { 'Biweekly', 'Daily', 'Monthly', 'Weekly',  }

def check_update_outlet_request_visit_frequency(value: str) -> UpdateOutletRequestVisitFrequency:
    if value in UPDATE_OUTLET_REQUEST_VISIT_FREQUENCY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_OUTLET_REQUEST_VISIT_FREQUENCY_VALUES!r}")
