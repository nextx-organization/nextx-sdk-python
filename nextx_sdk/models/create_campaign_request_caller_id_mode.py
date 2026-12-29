from typing import Literal

CreateCampaignRequestCallerIdMode = Literal['agent', 'carrier', 'shared']

CREATE_CAMPAIGN_REQUEST_CALLER_ID_MODE_VALUES: set[CreateCampaignRequestCallerIdMode] = { 'agent', 'carrier', 'shared',  }

def check_create_campaign_request_caller_id_mode(value: str) -> CreateCampaignRequestCallerIdMode:
    if value in CREATE_CAMPAIGN_REQUEST_CALLER_ID_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_CAMPAIGN_REQUEST_CALLER_ID_MODE_VALUES!r}")
