from typing import Literal

ProductionOrderMaterialDtoKind = Literal['NON_STOCK', 'PURCHASE_TO_ORDER', 'STOCK']

PRODUCTION_ORDER_MATERIAL_DTO_KIND_VALUES: set[ProductionOrderMaterialDtoKind] = { 'NON_STOCK', 'PURCHASE_TO_ORDER', 'STOCK',  }

def check_production_order_material_dto_kind(value: str) -> ProductionOrderMaterialDtoKind:
    if value in PRODUCTION_ORDER_MATERIAL_DTO_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRODUCTION_ORDER_MATERIAL_DTO_KIND_VALUES!r}")
