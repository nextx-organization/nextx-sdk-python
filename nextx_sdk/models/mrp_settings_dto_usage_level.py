from typing import Literal

MrpSettingsDtoUsageLevel = Literal['FULL', 'OPERATIONS', 'SINGLE']

MRP_SETTINGS_DTO_USAGE_LEVEL_VALUES: set[MrpSettingsDtoUsageLevel] = { 'FULL', 'OPERATIONS', 'SINGLE',  }

def check_mrp_settings_dto_usage_level(value: str) -> MrpSettingsDtoUsageLevel:
    if value in MRP_SETTINGS_DTO_USAGE_LEVEL_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {MRP_SETTINGS_DTO_USAGE_LEVEL_VALUES!r}")
