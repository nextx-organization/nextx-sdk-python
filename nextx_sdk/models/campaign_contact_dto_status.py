from typing import Literal

CampaignContactDtoStatus = Literal['abandoned', 'answered', 'dialing', 'done', 'pending', 'retry', 'skipped']

CAMPAIGN_CONTACT_DTO_STATUS_VALUES: set[CampaignContactDtoStatus] = { 'abandoned', 'answered', 'dialing', 'done', 'pending', 'retry', 'skipped',  }

def check_campaign_contact_dto_status(value: str) -> CampaignContactDtoStatus:
    if value in CAMPAIGN_CONTACT_DTO_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CAMPAIGN_CONTACT_DTO_STATUS_VALUES!r}")
