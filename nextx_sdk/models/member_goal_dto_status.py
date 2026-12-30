from typing import Literal

MemberGoalDtoStatus = Literal['ACHIEVED', 'CLOSED', 'OPEN']

MEMBER_GOAL_DTO_STATUS_VALUES: set[MemberGoalDtoStatus] = { 'ACHIEVED', 'CLOSED', 'OPEN',  }

def check_member_goal_dto_status(value: str) -> MemberGoalDtoStatus:
    if value in MEMBER_GOAL_DTO_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {MEMBER_GOAL_DTO_STATUS_VALUES!r}")
