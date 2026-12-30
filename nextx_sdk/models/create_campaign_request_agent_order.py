from typing import Literal

CreateCampaignRequestAgentOrder = Literal['longest_idle', 'queue_order']

CREATE_CAMPAIGN_REQUEST_AGENT_ORDER_VALUES: set[CreateCampaignRequestAgentOrder] = { 'longest_idle', 'queue_order',  }

def check_create_campaign_request_agent_order(value: str) -> CreateCampaignRequestAgentOrder:
    if value in CREATE_CAMPAIGN_REQUEST_AGENT_ORDER_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_CAMPAIGN_REQUEST_AGENT_ORDER_VALUES!r}")
