from typing import Literal

CampaignDetailDtoOwnerOutsideGroup = Literal['any', 'skip']

CAMPAIGN_DETAIL_DTO_OWNER_OUTSIDE_GROUP_VALUES: set[CampaignDetailDtoOwnerOutsideGroup] = { 'any', 'skip',  }

def check_campaign_detail_dto_owner_outside_group(value: str) -> CampaignDetailDtoOwnerOutsideGroup:
    if value in CAMPAIGN_DETAIL_DTO_OWNER_OUTSIDE_GROUP_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CAMPAIGN_DETAIL_DTO_OWNER_OUTSIDE_GROUP_VALUES!r}")
