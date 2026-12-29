from typing import Literal

CreateOutletRequestVisitFrequency = Literal['Biweekly', 'Daily', 'Monthly', 'Weekly']

CREATE_OUTLET_REQUEST_VISIT_FREQUENCY_VALUES: set[CreateOutletRequestVisitFrequency] = { 'Biweekly', 'Daily', 'Monthly', 'Weekly',  }

def check_create_outlet_request_visit_frequency(value: str) -> CreateOutletRequestVisitFrequency:
    if value in CREATE_OUTLET_REQUEST_VISIT_FREQUENCY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_OUTLET_REQUEST_VISIT_FREQUENCY_VALUES!r}")
