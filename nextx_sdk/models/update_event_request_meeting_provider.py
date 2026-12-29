from typing import Literal

UpdateEventRequestMeetingProvider = Literal['google_meet', 'microsoft_teams', 'nextx_meet', 'none']

UPDATE_EVENT_REQUEST_MEETING_PROVIDER_VALUES: set[UpdateEventRequestMeetingProvider] = { 'google_meet', 'microsoft_teams', 'nextx_meet', 'none',  }

def check_update_event_request_meeting_provider(value: str) -> UpdateEventRequestMeetingProvider:
    if value in UPDATE_EVENT_REQUEST_MEETING_PROVIDER_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_EVENT_REQUEST_MEETING_PROVIDER_VALUES!r}")
