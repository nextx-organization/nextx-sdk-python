from typing import Literal

ProjectCostDtoKind = Literal['DESIGN', 'INSTALL', 'LABOR', 'OTHER', 'SERVICE', 'TRANSPORT']

PROJECT_COST_DTO_KIND_VALUES: set[ProjectCostDtoKind] = { 'DESIGN', 'INSTALL', 'LABOR', 'OTHER', 'SERVICE', 'TRANSPORT',  }

def check_project_cost_dto_kind(value: str) -> ProjectCostDtoKind:
    if value in PROJECT_COST_DTO_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PROJECT_COST_DTO_KIND_VALUES!r}")
