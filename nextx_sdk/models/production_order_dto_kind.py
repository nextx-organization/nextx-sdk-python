from typing import Literal

ProductionOrderDtoKind = Literal['DISASSEMBLY', 'NORMAL', 'REPAIR', 'REWORK', 'TRIAL']

PRODUCTION_ORDER_DTO_KIND_VALUES: set[ProductionOrderDtoKind] = { 'DISASSEMBLY', 'NORMAL', 'REPAIR', 'REWORK', 'TRIAL',  }

def check_production_order_dto_kind(value: str) -> ProductionOrderDtoKind:
    if value in PRODUCTION_ORDER_DTO_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRODUCTION_ORDER_DTO_KIND_VALUES!r}")
