from typing import Literal

ProductionOrderDtoBlockedType0Item = Literal['CLOSE', 'CONFIRM', 'ISSUE', 'NONE', 'RECEIVE', 'RELEASE']

PRODUCTION_ORDER_DTO_BLOCKED_TYPE_0_ITEM_VALUES: set[ProductionOrderDtoBlockedType0Item] = { 'CLOSE', 'CONFIRM', 'ISSUE', 'NONE', 'RECEIVE', 'RELEASE',  }

def check_production_order_dto_blocked_type_0_item(value: str) -> ProductionOrderDtoBlockedType0Item:
    if value in PRODUCTION_ORDER_DTO_BLOCKED_TYPE_0_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRODUCTION_ORDER_DTO_BLOCKED_TYPE_0_ITEM_VALUES!r}")
