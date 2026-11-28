from typing import Literal

ConversationsListKind = Literal['Comment', 'Message']

CONVERSATIONS_LIST_KIND_VALUES: set[ConversationsListKind] = { 'Comment', 'Message',  }

def check_conversations_list_kind(value: str) -> ConversationsListKind:
    if value in CONVERSATIONS_LIST_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CONVERSATIONS_LIST_KIND_VALUES!r}")
