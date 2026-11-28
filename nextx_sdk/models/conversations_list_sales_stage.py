from typing import Literal

ConversationsListSalesStage = Literal['Consulting', 'Lost', 'New', 'None', 'Quoted', 'Won']

CONVERSATIONS_LIST_SALES_STAGE_VALUES: set[ConversationsListSalesStage] = { 'Consulting', 'Lost', 'New', 'None', 'Quoted', 'Won',  }

def check_conversations_list_sales_stage(value: str) -> ConversationsListSalesStage:
    if value in CONVERSATIONS_LIST_SALES_STAGE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CONVERSATIONS_LIST_SALES_STAGE_VALUES!r}")
