from typing import Literal

SettingsDisplayGetXClientType = Literal['mobile', 'web']

SETTINGS_DISPLAY_GET_X_CLIENT_TYPE_VALUES: set[SettingsDisplayGetXClientType] = { 'mobile', 'web',  }

def check_settings_display_get_x_client_type(value: str) -> SettingsDisplayGetXClientType:
    if value in SETTINGS_DISPLAY_GET_X_CLIENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SETTINGS_DISPLAY_GET_X_CLIENT_TYPE_VALUES!r}")
