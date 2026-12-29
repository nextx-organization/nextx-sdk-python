from typing import Literal

MrpSettingsDtoAutoBackorder = Literal['ALWAYS', 'ASK', 'NEVER']

MRP_SETTINGS_DTO_AUTO_BACKORDER_VALUES: set[MrpSettingsDtoAutoBackorder] = { 'ALWAYS', 'ASK', 'NEVER',  }

def check_mrp_settings_dto_auto_backorder(value: str) -> MrpSettingsDtoAutoBackorder:
    if value in MRP_SETTINGS_DTO_AUTO_BACKORDER_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {MRP_SETTINGS_DTO_AUTO_BACKORDER_VALUES!r}")
