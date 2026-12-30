from typing import Literal

ProductionOrderSummaryDtoOriginLink = Literal['REWORK', 'SPLIT']

PRODUCTION_ORDER_SUMMARY_DTO_ORIGIN_LINK_VALUES: set[ProductionOrderSummaryDtoOriginLink] = { 'REWORK', 'SPLIT',  }

def check_production_order_summary_dto_origin_link(value: str) -> ProductionOrderSummaryDtoOriginLink:
    if value in PRODUCTION_ORDER_SUMMARY_DTO_ORIGIN_LINK_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRODUCTION_ORDER_SUMMARY_DTO_ORIGIN_LINK_VALUES!r}")
