from typing import Literal

RegistrationsByPeriodDtoGroupBy = Literal['MONTH', 'QUARTER', 'YEAR']

REGISTRATIONS_BY_PERIOD_DTO_GROUP_BY_VALUES: set[RegistrationsByPeriodDtoGroupBy] = { 'MONTH', 'QUARTER', 'YEAR',  }

def check_registrations_by_period_dto_group_by(value: str) -> RegistrationsByPeriodDtoGroupBy:
    if value in REGISTRATIONS_BY_PERIOD_DTO_GROUP_BY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {REGISTRATIONS_BY_PERIOD_DTO_GROUP_BY_VALUES!r}")
