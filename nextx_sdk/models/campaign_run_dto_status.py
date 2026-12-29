from typing import Literal

CampaignRunDtoStatus = Literal['cancelled', 'completed', 'paused', 'running']

CAMPAIGN_RUN_DTO_STATUS_VALUES: set[CampaignRunDtoStatus] = { 'cancelled', 'completed', 'paused', 'running',  }

def check_campaign_run_dto_status(value: str) -> CampaignRunDtoStatus:
    if value in CAMPAIGN_RUN_DTO_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CAMPAIGN_RUN_DTO_STATUS_VALUES!r}")
