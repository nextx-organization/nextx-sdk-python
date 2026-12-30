from typing import Literal

OrderStatusTagDtoWithin = Literal['CANCELLED', 'CLOSED', 'DRAFT', 'IN_PROGRESS', 'RELEASED', 'TO_CLOSE']

ORDER_STATUS_TAG_DTO_WITHIN_VALUES: set[OrderStatusTagDtoWithin] = { 'CANCELLED', 'CLOSED', 'DRAFT', 'IN_PROGRESS', 'RELEASED', 'TO_CLOSE',  }

def check_order_status_tag_dto_within(value: str) -> OrderStatusTagDtoWithin:
    if value in ORDER_STATUS_TAG_DTO_WITHIN_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ORDER_STATUS_TAG_DTO_WITHIN_VALUES!r}")
