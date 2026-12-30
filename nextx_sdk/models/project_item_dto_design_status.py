from typing import Literal

ProjectItemDtoDesignStatus = Literal['APPROVED', 'DRAWING', 'NONE', 'REVISING']

PROJECT_ITEM_DTO_DESIGN_STATUS_VALUES: set[ProjectItemDtoDesignStatus] = { 'APPROVED', 'DRAWING', 'NONE', 'REVISING',  }

def check_project_item_dto_design_status(value: str) -> ProjectItemDtoDesignStatus:
    if value in PROJECT_ITEM_DTO_DESIGN_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PROJECT_ITEM_DTO_DESIGN_STATUS_VALUES!r}")
