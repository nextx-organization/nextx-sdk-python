from typing import Literal

CheckinsByPeriodDtoGroupBy = Literal['MONTH', 'QUARTER', 'YEAR']

CHECKINS_BY_PERIOD_DTO_GROUP_BY_VALUES: set[CheckinsByPeriodDtoGroupBy] = { 'MONTH', 'QUARTER', 'YEAR',  }

def check_checkins_by_period_dto_group_by(value: str) -> CheckinsByPeriodDtoGroupBy:
    if value in CHECKINS_BY_PERIOD_DTO_GROUP_BY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CHECKINS_BY_PERIOD_DTO_GROUP_BY_VALUES!r}")
