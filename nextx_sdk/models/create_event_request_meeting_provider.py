from typing import Literal

CreateEventRequestMeetingProvider = Literal['google_meet', 'microsoft_teams', 'nextx_meet', 'none']

CREATE_EVENT_REQUEST_MEETING_PROVIDER_VALUES: set[CreateEventRequestMeetingProvider] = { 'google_meet', 'microsoft_teams', 'nextx_meet', 'none',  }

def check_create_event_request_meeting_provider(value: str) -> CreateEventRequestMeetingProvider:
    if value in CREATE_EVENT_REQUEST_MEETING_PROVIDER_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_EVENT_REQUEST_MEETING_PROVIDER_VALUES!r}")
