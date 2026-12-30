from typing import Literal

EquipmentGetCondition = Literal['DOWN', 'MAINTENANCE', 'READY', 'RETIRED', 'RUNNING']

EQUIPMENT_GET_CONDITION_VALUES: set[EquipmentGetCondition] = { 'DOWN', 'MAINTENANCE', 'READY', 'RETIRED', 'RUNNING',  }

def check_equipment_get_condition(value: str) -> EquipmentGetCondition:
    if value in EQUIPMENT_GET_CONDITION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {EQUIPMENT_GET_CONDITION_VALUES!r}")
