from typing import Literal

UpdateLeadScreenSettingsRequestMode = Literal['all', 'keep_closed', 'unpaid']

UPDATE_LEAD_SCREEN_SETTINGS_REQUEST_MODE_VALUES: set[UpdateLeadScreenSettingsRequestMode] = { 'all', 'keep_closed', 'unpaid',  }

def check_update_lead_screen_settings_request_mode(value: str) -> UpdateLeadScreenSettingsRequestMode:
    if value in UPDATE_LEAD_SCREEN_SETTINGS_REQUEST_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_LEAD_SCREEN_SETTINGS_REQUEST_MODE_VALUES!r}")
