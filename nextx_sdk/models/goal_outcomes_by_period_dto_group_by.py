from typing import Literal

GoalOutcomesByPeriodDtoGroupBy = Literal['MONTH', 'QUARTER', 'YEAR']

GOAL_OUTCOMES_BY_PERIOD_DTO_GROUP_BY_VALUES: set[GoalOutcomesByPeriodDtoGroupBy] = { 'MONTH', 'QUARTER', 'YEAR',  }

def check_goal_outcomes_by_period_dto_group_by(value: str) -> GoalOutcomesByPeriodDtoGroupBy:
    if value in GOAL_OUTCOMES_BY_PERIOD_DTO_GROUP_BY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GOAL_OUTCOMES_BY_PERIOD_DTO_GROUP_BY_VALUES!r}")
