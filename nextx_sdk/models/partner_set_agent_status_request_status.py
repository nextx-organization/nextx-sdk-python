from typing import Literal

PartnerSetAgentStatusRequestStatus = Literal['available', 'offline', 'paused']

PARTNER_SET_AGENT_STATUS_REQUEST_STATUS_VALUES: set[PartnerSetAgentStatusRequestStatus] = { 'available', 'offline', 'paused',  }

def check_partner_set_agent_status_request_status(value: str) -> PartnerSetAgentStatusRequestStatus:
    if value in PARTNER_SET_AGENT_STATUS_REQUEST_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PARTNER_SET_AGENT_STATUS_REQUEST_STATUS_VALUES!r}")
