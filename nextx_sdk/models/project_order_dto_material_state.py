from typing import Literal

ProjectOrderDtoMaterialState = Literal['EXPECTED', 'LATE', 'READY', 'SHORT', 'UNCHECKED']

PROJECT_ORDER_DTO_MATERIAL_STATE_VALUES: set[ProjectOrderDtoMaterialState] = { 'EXPECTED', 'LATE', 'READY', 'SHORT', 'UNCHECKED',  }

def check_project_order_dto_material_state(value: str) -> ProjectOrderDtoMaterialState:
    if value in PROJECT_ORDER_DTO_MATERIAL_STATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PROJECT_ORDER_DTO_MATERIAL_STATE_VALUES!r}")
