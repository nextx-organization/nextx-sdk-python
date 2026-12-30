from typing import Literal

EquipmentDtoCondition = Literal['DOWN', 'MAINTENANCE', 'READY', 'RETIRED', 'RUNNING']

EQUIPMENT_DTO_CONDITION_VALUES: set[EquipmentDtoCondition] = { 'DOWN', 'MAINTENANCE', 'READY', 'RETIRED', 'RUNNING',  }

def check_equipment_dto_condition(value: str) -> EquipmentDtoCondition:
    if value in EQUIPMENT_DTO_CONDITION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {EQUIPMENT_DTO_CONDITION_VALUES!r}")
