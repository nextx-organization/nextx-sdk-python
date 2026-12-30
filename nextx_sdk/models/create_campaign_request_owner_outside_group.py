from typing import Literal

CreateCampaignRequestOwnerOutsideGroup = Literal['any', 'skip']

CREATE_CAMPAIGN_REQUEST_OWNER_OUTSIDE_GROUP_VALUES: set[CreateCampaignRequestOwnerOutsideGroup] = { 'any', 'skip',  }

def check_create_campaign_request_owner_outside_group(value: str) -> CreateCampaignRequestOwnerOutsideGroup:
    if value in CREATE_CAMPAIGN_REQUEST_OWNER_OUTSIDE_GROUP_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_CAMPAIGN_REQUEST_OWNER_OUTSIDE_GROUP_VALUES!r}")
