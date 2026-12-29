from typing import Literal

GoalProgressDtoBucket = Literal['AVERAGE', 'GOOD', 'NONE']

GOAL_PROGRESS_DTO_BUCKET_VALUES: set[GoalProgressDtoBucket] = { 'AVERAGE', 'GOOD', 'NONE',  }

def check_goal_progress_dto_bucket(value: str) -> GoalProgressDtoBucket:
    if value in GOAL_PROGRESS_DTO_BUCKET_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GOAL_PROGRESS_DTO_BUCKET_VALUES!r}")
