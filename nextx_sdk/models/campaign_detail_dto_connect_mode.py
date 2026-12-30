from typing import Literal

CampaignDetailDtoConnectMode = Literal['agent_first', 'customer_first']

CAMPAIGN_DETAIL_DTO_CONNECT_MODE_VALUES: set[CampaignDetailDtoConnectMode] = { 'agent_first', 'customer_first',  }

def check_campaign_detail_dto_connect_mode(value: str) -> CampaignDetailDtoConnectMode:
    if value in CAMPAIGN_DETAIL_DTO_CONNECT_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CAMPAIGN_DETAIL_DTO_CONNECT_MODE_VALUES!r}")
