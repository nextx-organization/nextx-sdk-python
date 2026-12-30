from typing import Literal

CreateCampaignRequestConnectMode = Literal['agent_first', 'customer_first']

CREATE_CAMPAIGN_REQUEST_CONNECT_MODE_VALUES: set[CreateCampaignRequestConnectMode] = { 'agent_first', 'customer_first',  }

def check_create_campaign_request_connect_mode(value: str) -> CreateCampaignRequestConnectMode:
    if value in CREATE_CAMPAIGN_REQUEST_CONNECT_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_CAMPAIGN_REQUEST_CONNECT_MODE_VALUES!r}")
