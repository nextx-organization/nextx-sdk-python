from typing import Literal

MemberGoalDtoSource = Literal['PROGRAM', 'STAFF']

MEMBER_GOAL_DTO_SOURCE_VALUES: set[MemberGoalDtoSource] = { 'PROGRAM', 'STAFF',  }

def check_member_goal_dto_source(value: str) -> MemberGoalDtoSource:
    if value in MEMBER_GOAL_DTO_SOURCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {MEMBER_GOAL_DTO_SOURCE_VALUES!r}")
