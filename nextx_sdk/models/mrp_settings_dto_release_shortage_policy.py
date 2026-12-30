from typing import Literal

MrpSettingsDtoReleaseShortagePolicy = Literal['ALLOW', 'APPROVE', 'BLOCK', 'WARN']

MRP_SETTINGS_DTO_RELEASE_SHORTAGE_POLICY_VALUES: set[MrpSettingsDtoReleaseShortagePolicy] = { 'ALLOW', 'APPROVE', 'BLOCK', 'WARN',  }

def check_mrp_settings_dto_release_shortage_policy(value: str) -> MrpSettingsDtoReleaseShortagePolicy:
    if value in MRP_SETTINGS_DTO_RELEASE_SHORTAGE_POLICY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {MRP_SETTINGS_DTO_RELEASE_SHORTAGE_POLICY_VALUES!r}")
