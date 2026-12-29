from typing import Literal

ResultSetItemDtoAction = Literal['add_blocklist', 'exclude_30d', 'mark_wrong_number', 'none', 'retry_later', 'schedule_callback', 'set_stage_customer', 'set_stage_prospect']

RESULT_SET_ITEM_DTO_ACTION_VALUES: set[ResultSetItemDtoAction] = { 'add_blocklist', 'exclude_30d', 'mark_wrong_number', 'none', 'retry_later', 'schedule_callback', 'set_stage_customer', 'set_stage_prospect',  }

def check_result_set_item_dto_action(value: str) -> ResultSetItemDtoAction:
    if value in RESULT_SET_ITEM_DTO_ACTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RESULT_SET_ITEM_DTO_ACTION_VALUES!r}")
