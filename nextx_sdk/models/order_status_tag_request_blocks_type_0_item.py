from typing import Literal

OrderStatusTagRequestBlocksType0Item = Literal['CLOSE', 'CONFIRM', 'ISSUE', 'NONE', 'RECEIVE', 'RELEASE']

ORDER_STATUS_TAG_REQUEST_BLOCKS_TYPE_0_ITEM_VALUES: set[OrderStatusTagRequestBlocksType0Item] = { 'CLOSE', 'CONFIRM', 'ISSUE', 'NONE', 'RECEIVE', 'RELEASE',  }

def check_order_status_tag_request_blocks_type_0_item(value: str) -> OrderStatusTagRequestBlocksType0Item:
    if value in ORDER_STATUS_TAG_REQUEST_BLOCKS_TYPE_0_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ORDER_STATUS_TAG_REQUEST_BLOCKS_TYPE_0_ITEM_VALUES!r}")
