from typing import Literal

AppMessageRequestType = Literal['File', 'Image', 'Text']

APP_MESSAGE_REQUEST_TYPE_VALUES: set[AppMessageRequestType] = { 'File', 'Image', 'Text',  }

def check_app_message_request_type(value: str) -> AppMessageRequestType:
    if value in APP_MESSAGE_REQUEST_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {APP_MESSAGE_REQUEST_TYPE_VALUES!r}")
