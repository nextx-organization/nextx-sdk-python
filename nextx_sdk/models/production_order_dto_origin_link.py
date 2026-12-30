from typing import Literal

ProductionOrderDtoOriginLink = Literal['REWORK', 'SPLIT']

PRODUCTION_ORDER_DTO_ORIGIN_LINK_VALUES: set[ProductionOrderDtoOriginLink] = { 'REWORK', 'SPLIT',  }

def check_production_order_dto_origin_link(value: str) -> ProductionOrderDtoOriginLink:
    if value in PRODUCTION_ORDER_DTO_ORIGIN_LINK_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRODUCTION_ORDER_DTO_ORIGIN_LINK_VALUES!r}")
