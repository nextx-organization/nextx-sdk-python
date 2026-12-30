from typing import Literal

CreateCampaignRequestDialerMode = Literal['power', 'predictive', 'preview', 'progressive']

CREATE_CAMPAIGN_REQUEST_DIALER_MODE_VALUES: set[CreateCampaignRequestDialerMode] = { 'power', 'predictive', 'preview', 'progressive',  }

def check_create_campaign_request_dialer_mode(value: str) -> CreateCampaignRequestDialerMode:
    if value in CREATE_CAMPAIGN_REQUEST_DIALER_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_CAMPAIGN_REQUEST_DIALER_MODE_VALUES!r}")
