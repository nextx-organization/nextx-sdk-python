from typing import Literal

OrderStatusTagRequestWithin = Literal['CANCELLED', 'CLOSED', 'DRAFT', 'IN_PROGRESS', 'RELEASED', 'TO_CLOSE']

ORDER_STATUS_TAG_REQUEST_WITHIN_VALUES: set[OrderStatusTagRequestWithin] = { 'CANCELLED', 'CLOSED', 'DRAFT', 'IN_PROGRESS', 'RELEASED', 'TO_CLOSE',  }

def check_order_status_tag_request_within(value: str) -> OrderStatusTagRequestWithin:
    if value in ORDER_STATUS_TAG_REQUEST_WITHIN_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ORDER_STATUS_TAG_REQUEST_WITHIN_VALUES!r}")
