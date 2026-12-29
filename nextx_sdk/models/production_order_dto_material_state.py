from typing import Literal

ProductionOrderDtoMaterialState = Literal['EXPECTED', 'LATE', 'READY', 'SHORT', 'UNCHECKED']

PRODUCTION_ORDER_DTO_MATERIAL_STATE_VALUES: set[ProductionOrderDtoMaterialState] = { 'EXPECTED', 'LATE', 'READY', 'SHORT', 'UNCHECKED',  }

def check_production_order_dto_material_state(value: str) -> ProductionOrderDtoMaterialState:
    if value in PRODUCTION_ORDER_DTO_MATERIAL_STATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRODUCTION_ORDER_DTO_MATERIAL_STATE_VALUES!r}")
