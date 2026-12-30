from typing import Literal

MrpSettingsDtoConsumptionPolicy = Literal['ALLOW', 'BLOCK', 'WARN_APPROVE']

MRP_SETTINGS_DTO_CONSUMPTION_POLICY_VALUES: set[MrpSettingsDtoConsumptionPolicy] = { 'ALLOW', 'BLOCK', 'WARN_APPROVE',  }

def check_mrp_settings_dto_consumption_policy(value: str) -> MrpSettingsDtoConsumptionPolicy:
    if value in MRP_SETTINGS_DTO_CONSUMPTION_POLICY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {MRP_SETTINGS_DTO_CONSUMPTION_POLICY_VALUES!r}")
