from typing import Literal

ConversationsListStatusesItem = Literal['BotHandling', 'Open', 'Resolved', 'WaitingAgent']

CONVERSATIONS_LIST_STATUSES_ITEM_VALUES: set[ConversationsListStatusesItem] = { 'BotHandling', 'Open', 'Resolved', 'WaitingAgent',  }

def check_conversations_list_statuses_item(value: str) -> ConversationsListStatusesItem:
    if value in CONVERSATIONS_LIST_STATUSES_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CONVERSATIONS_LIST_STATUSES_ITEM_VALUES!r}")
