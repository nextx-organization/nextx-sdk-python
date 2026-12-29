from typing import Literal

ProductionOrderSummaryDtoMaterialState = Literal['EXPECTED', 'LATE', 'READY', 'SHORT', 'UNCHECKED']

PRODUCTION_ORDER_SUMMARY_DTO_MATERIAL_STATE_VALUES: set[ProductionOrderSummaryDtoMaterialState] = { 'EXPECTED', 'LATE', 'READY', 'SHORT', 'UNCHECKED',  }

def check_production_order_summary_dto_material_state(value: str) -> ProductionOrderSummaryDtoMaterialState:
    if value in PRODUCTION_ORDER_SUMMARY_DTO_MATERIAL_STATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRODUCTION_ORDER_SUMMARY_DTO_MATERIAL_STATE_VALUES!r}")
