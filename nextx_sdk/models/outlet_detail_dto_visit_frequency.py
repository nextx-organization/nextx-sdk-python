from typing import Literal

OutletDetailDtoVisitFrequency = Literal['Biweekly', 'Daily', 'Monthly', 'Weekly']

OUTLET_DETAIL_DTO_VISIT_FREQUENCY_VALUES: set[OutletDetailDtoVisitFrequency] = { 'Biweekly', 'Daily', 'Monthly', 'Weekly',  }

def check_outlet_detail_dto_visit_frequency(value: str) -> OutletDetailDtoVisitFrequency:
    if value in OUTLET_DETAIL_DTO_VISIT_FREQUENCY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OUTLET_DETAIL_DTO_VISIT_FREQUENCY_VALUES!r}")
