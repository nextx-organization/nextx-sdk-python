from typing import Literal

PromotionConditionsDtoOrderChannel = Literal['App', 'Both', 'Counter']

PROMOTION_CONDITIONS_DTO_ORDER_CHANNEL_VALUES: set[PromotionConditionsDtoOrderChannel] = { 'App', 'Both', 'Counter',  }

def check_promotion_conditions_dto_order_channel(value: str) -> PromotionConditionsDtoOrderChannel:
    if value in PROMOTION_CONDITIONS_DTO_ORDER_CHANNEL_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PROMOTION_CONDITIONS_DTO_ORDER_CHANNEL_VALUES!r}")
