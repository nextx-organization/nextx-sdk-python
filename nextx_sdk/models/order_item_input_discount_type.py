from typing import Literal

OrderItemInputDiscountType = Literal['AMOUNT', 'PERCENT']

ORDER_ITEM_INPUT_DISCOUNT_TYPE_VALUES: set[OrderItemInputDiscountType] = { 'AMOUNT', 'PERCENT',  }

def check_order_item_input_discount_type(value: str) -> OrderItemInputDiscountType:
    if value in ORDER_ITEM_INPUT_DISCOUNT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ORDER_ITEM_INPUT_DISCOUNT_TYPE_VALUES!r}")
