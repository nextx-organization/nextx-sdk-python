from typing import Literal

UpdateEventRequestEventType = Literal['busy', 'deadline', 'meeting']

UPDATE_EVENT_REQUEST_EVENT_TYPE_VALUES: set[UpdateEventRequestEventType] = { 'busy', 'deadline', 'meeting',  }

def check_update_event_request_event_type(value: str) -> UpdateEventRequestEventType:
    if value in UPDATE_EVENT_REQUEST_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_EVENT_REQUEST_EVENT_TYPE_VALUES!r}")
