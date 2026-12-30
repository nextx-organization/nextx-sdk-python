from typing import Literal

MembersTotalsGetMemberStatus = Literal['ACTIVE', 'CANCELLED', 'EXPIRED', 'EXPIRING_SOON', 'FROZEN', 'NOT_ACTIVATED', 'NOT_REGISTERED', 'NOT_STARTED', 'OUT_OF_SESSIONS', 'TRANSFERRED']

MEMBERS_TOTALS_GET_MEMBER_STATUS_VALUES: set[MembersTotalsGetMemberStatus] = { 'ACTIVE', 'CANCELLED', 'EXPIRED', 'EXPIRING_SOON', 'FROZEN', 'NOT_ACTIVATED', 'NOT_REGISTERED', 'NOT_STARTED', 'OUT_OF_SESSIONS', 'TRANSFERRED',  }

def check_members_totals_get_member_status(value: str) -> MembersTotalsGetMemberStatus:
    if value in MEMBERS_TOTALS_GET_MEMBER_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {MEMBERS_TOTALS_GET_MEMBER_STATUS_VALUES!r}")
