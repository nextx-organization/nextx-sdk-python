from typing import Literal

UpdateEventRequestScope = Literal['all', 'this']

UPDATE_EVENT_REQUEST_SCOPE_VALUES: set[UpdateEventRequestScope] = { 'all', 'this',  }

def check_update_event_request_scope(value: str) -> UpdateEventRequestScope:
    if value in UPDATE_EVENT_REQUEST_SCOPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_EVENT_REQUEST_SCOPE_VALUES!r}")
