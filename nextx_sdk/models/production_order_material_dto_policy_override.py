from typing import Literal

ProductionOrderMaterialDtoPolicyOverride = Literal['ALLOW', 'BLOCK', 'WARN_APPROVE']

PRODUCTION_ORDER_MATERIAL_DTO_POLICY_OVERRIDE_VALUES: set[ProductionOrderMaterialDtoPolicyOverride] = { 'ALLOW', 'BLOCK', 'WARN_APPROVE',  }

def check_production_order_material_dto_policy_override(value: str) -> ProductionOrderMaterialDtoPolicyOverride:
    if value in PRODUCTION_ORDER_MATERIAL_DTO_POLICY_OVERRIDE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRODUCTION_ORDER_MATERIAL_DTO_POLICY_OVERRIDE_VALUES!r}")
