from typing import Literal

CreateEventRequestEventType = Literal['busy', 'deadline', 'meeting']

CREATE_EVENT_REQUEST_EVENT_TYPE_VALUES: set[CreateEventRequestEventType] = { 'busy', 'deadline', 'meeting',  }

def check_create_event_request_event_type(value: str) -> CreateEventRequestEventType:
    if value in CREATE_EVENT_REQUEST_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_EVENT_REQUEST_EVENT_TYPE_VALUES!r}")
