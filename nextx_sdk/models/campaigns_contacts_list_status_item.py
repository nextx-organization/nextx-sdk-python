from typing import Literal

CampaignsContactsListStatusItem = Literal['abandoned', 'answered', 'dialing', 'done', 'pending', 'retry', 'skipped']

CAMPAIGNS_CONTACTS_LIST_STATUS_ITEM_VALUES: set[CampaignsContactsListStatusItem] = { 'abandoned', 'answered', 'dialing', 'done', 'pending', 'retry', 'skipped',  }

def check_campaigns_contacts_list_status_item(value: str) -> CampaignsContactsListStatusItem:
    if value in CAMPAIGNS_CONTACTS_LIST_STATUS_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CAMPAIGNS_CONTACTS_LIST_STATUS_ITEM_VALUES!r}")
