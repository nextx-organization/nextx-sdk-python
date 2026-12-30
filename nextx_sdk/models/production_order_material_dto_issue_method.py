from typing import Literal

ProductionOrderMaterialDtoIssueMethod = Literal['AUTO', 'BACKFLUSH', 'MANUAL', 'STAGE_BACKFLUSH']

PRODUCTION_ORDER_MATERIAL_DTO_ISSUE_METHOD_VALUES: set[ProductionOrderMaterialDtoIssueMethod] = { 'AUTO', 'BACKFLUSH', 'MANUAL', 'STAGE_BACKFLUSH',  }

def check_production_order_material_dto_issue_method(value: str) -> ProductionOrderMaterialDtoIssueMethod:
    if value in PRODUCTION_ORDER_MATERIAL_DTO_ISSUE_METHOD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRODUCTION_ORDER_MATERIAL_DTO_ISSUE_METHOD_VALUES!r}")
