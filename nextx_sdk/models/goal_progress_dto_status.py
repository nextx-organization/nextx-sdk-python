from typing import Literal

GoalProgressDtoStatus = Literal['BEHIND', 'CRITICAL', 'ON_TRACK']

GOAL_PROGRESS_DTO_STATUS_VALUES: set[GoalProgressDtoStatus] = { 'BEHIND', 'CRITICAL', 'ON_TRACK',  }

def check_goal_progress_dto_status(value: str) -> GoalProgressDtoStatus:
    if value in GOAL_PROGRESS_DTO_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GOAL_PROGRESS_DTO_STATUS_VALUES!r}")
