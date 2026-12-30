from typing import Literal

CampaignDetailDtoAgentOrder = Literal['longest_idle', 'queue_order']

CAMPAIGN_DETAIL_DTO_AGENT_ORDER_VALUES: set[CampaignDetailDtoAgentOrder] = { 'longest_idle', 'queue_order',  }

def check_campaign_detail_dto_agent_order(value: str) -> CampaignDetailDtoAgentOrder:
    if value in CAMPAIGN_DETAIL_DTO_AGENT_ORDER_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CAMPAIGN_DETAIL_DTO_AGENT_ORDER_VALUES!r}")
