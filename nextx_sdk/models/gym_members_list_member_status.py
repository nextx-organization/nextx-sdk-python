from typing import Literal

GymMembersListMemberStatus = Literal['ACTIVE', 'CANCELLED', 'EXPIRED', 'EXPIRING_SOON', 'FROZEN', 'NOT_ACTIVATED', 'NOT_REGISTERED', 'NOT_STARTED', 'OUT_OF_SESSIONS', 'TRANSFERRED']

GYM_MEMBERS_LIST_MEMBER_STATUS_VALUES: set[GymMembersListMemberStatus] = { 'ACTIVE', 'CANCELLED', 'EXPIRED', 'EXPIRING_SOON', 'FROZEN', 'NOT_ACTIVATED', 'NOT_REGISTERED', 'NOT_STARTED', 'OUT_OF_SESSIONS', 'TRANSFERRED',  }

def check_gym_members_list_member_status(value: str) -> GymMembersListMemberStatus:
    if value in GYM_MEMBERS_LIST_MEMBER_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GYM_MEMBERS_LIST_MEMBER_STATUS_VALUES!r}")
