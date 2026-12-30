from typing import Literal

UpdateOrderItemRequestDiscountType = Literal['AMOUNT', 'PERCENT']

UPDATE_ORDER_ITEM_REQUEST_DISCOUNT_TYPE_VALUES: set[UpdateOrderItemRequestDiscountType] = { 'AMOUNT', 'PERCENT',  }

def check_update_order_item_request_discount_type(value: str) -> UpdateOrderItemRequestDiscountType:
    if value in UPDATE_ORDER_ITEM_REQUEST_DISCOUNT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_ORDER_ITEM_REQUEST_DISCOUNT_TYPE_VALUES!r}")
