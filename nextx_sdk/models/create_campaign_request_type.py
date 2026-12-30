from typing import Literal

CreateCampaignRequestType = Literal['inbound', 'outbound']

CREATE_CAMPAIGN_REQUEST_TYPE_VALUES: set[CreateCampaignRequestType] = { 'inbound', 'outbound',  }

def check_create_campaign_request_type(value: str) -> CreateCampaignRequestType:
    if value in CREATE_CAMPAIGN_REQUEST_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_CAMPAIGN_REQUEST_TYPE_VALUES!r}")
