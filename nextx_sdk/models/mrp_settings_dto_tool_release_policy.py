from typing import Literal

MrpSettingsDtoToolReleasePolicy = Literal['BLOCK', 'WARN']

MRP_SETTINGS_DTO_TOOL_RELEASE_POLICY_VALUES: set[MrpSettingsDtoToolReleasePolicy] = { 'BLOCK', 'WARN',  }

def check_mrp_settings_dto_tool_release_policy(value: str) -> MrpSettingsDtoToolReleasePolicy:
    if value in MRP_SETTINGS_DTO_TOOL_RELEASE_POLICY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {MRP_SETTINGS_DTO_TOOL_RELEASE_POLICY_VALUES!r}")
