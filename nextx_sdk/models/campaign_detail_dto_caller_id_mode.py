from typing import Literal

CampaignDetailDtoCallerIdMode = Literal['agent', 'carrier', 'shared']

CAMPAIGN_DETAIL_DTO_CALLER_ID_MODE_VALUES: set[CampaignDetailDtoCallerIdMode] = { 'agent', 'carrier', 'shared',  }

def check_campaign_detail_dto_caller_id_mode(value: str) -> CampaignDetailDtoCallerIdMode:
    if value in CAMPAIGN_DETAIL_DTO_CALLER_ID_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CAMPAIGN_DETAIL_DTO_CALLER_ID_MODE_VALUES!r}")
