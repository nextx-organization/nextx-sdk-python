from typing import Literal

ProductionOrderSummaryDtoKind = Literal['DISASSEMBLY', 'NORMAL', 'REPAIR', 'REWORK', 'TRIAL']

PRODUCTION_ORDER_SUMMARY_DTO_KIND_VALUES: set[ProductionOrderSummaryDtoKind] = { 'DISASSEMBLY', 'NORMAL', 'REPAIR', 'REWORK', 'TRIAL',  }

def check_production_order_summary_dto_kind(value: str) -> ProductionOrderSummaryDtoKind:
    if value in PRODUCTION_ORDER_SUMMARY_DTO_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRODUCTION_ORDER_SUMMARY_DTO_KIND_VALUES!r}")
