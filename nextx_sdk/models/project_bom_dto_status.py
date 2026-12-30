from typing import Literal

ProjectBomDtoStatus = Literal['ACTIVE', 'ARCHIVED', 'CONFIGURED', 'DRAFT']

PROJECT_BOM_DTO_STATUS_VALUES: set[ProjectBomDtoStatus] = { 'ACTIVE', 'ARCHIVED', 'CONFIGURED', 'DRAFT',  }

def check_project_bom_dto_status(value: str) -> ProjectBomDtoStatus:
    if value in PROJECT_BOM_DTO_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PROJECT_BOM_DTO_STATUS_VALUES!r}")
