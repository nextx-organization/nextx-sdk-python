from typing import Literal

ProjectOrderDtoKind = Literal['DISASSEMBLY', 'NORMAL', 'REPAIR', 'REWORK', 'TRIAL']

PROJECT_ORDER_DTO_KIND_VALUES: set[ProjectOrderDtoKind] = { 'DISASSEMBLY', 'NORMAL', 'REPAIR', 'REWORK', 'TRIAL',  }

def check_project_order_dto_kind(value: str) -> ProjectOrderDtoKind:
    if value in PROJECT_ORDER_DTO_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PROJECT_ORDER_DTO_KIND_VALUES!r}")
