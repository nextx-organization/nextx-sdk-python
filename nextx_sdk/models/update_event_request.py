from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_event_request_event_type import check_update_event_request_event_type
from ..models.update_event_request_event_type import UpdateEventRequestEventType
from ..models.update_event_request_meeting_provider import check_update_event_request_meeting_provider
from ..models.update_event_request_meeting_provider import UpdateEventRequestMeetingProvider
from ..models.update_event_request_scope import check_update_event_request_scope
from ..models.update_event_request_scope import UpdateEventRequestScope
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="UpdateEventRequest")



@_attrs_define
class UpdateEventRequest:
    

    title: None | str
    """ Tiêu đề """
    start_at: datetime.datetime
    """ Thời điểm bắt đầu """
    end_at: datetime.datetime
    """ Thời điểm kết thúc """
    event_type: UpdateEventRequestEventType
    """ Loại lịch """
    description: None | str | Unset = UNSET
    """ Mô tả """
    location: None | str | Unset = UNSET
    """ Địa điểm """
    all_day: bool | Unset = UNSET
    """ Việc hoặc lịch cả ngày, không có giờ """
    recurrence_rule: None | str | Unset = UNSET
    """ Luật lặp theo chuẩn iCalendar, ví dụ `FREQ=WEEKLY;BYDAY=MO` """
    remind_before_minutes: int | None | Unset = UNSET
    """ Nhắc trước bao nhiêu phút """
    room_ids: list[UUID] | None | Unset = UNSET
    """ Id các phòng họp """
    with_google_meet: bool | Unset = UNSET
    """ `true` để tạo phòng Google Meet """
    meeting_provider: UpdateEventRequestMeetingProvider | Unset = UNSET
    """ Nền tảng họp trực tuyến """
    calendar_id: None | Unset | UUID = UNSET
    """ Id lịch """
    scope: UpdateEventRequestScope | Unset = UNSET
    """ Phạm vi áp dụng """
    occurrence_start: datetime.datetime | None | Unset = UNSET
    """ Thời điểm bắt đầu của lần lặp cần thao tác. Bắt buộc khi `scope` là `this`. """





    def to_dict(self) -> dict[str, Any]:
        title: None | str
        title = self.title

        start_at = self.start_at.isoformat()

        end_at = self.end_at.isoformat()

        event_type: str = self.event_type

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        location: None | str | Unset
        if isinstance(self.location, Unset):
            location = UNSET
        else:
            location = self.location

        all_day = self.all_day

        recurrence_rule: None | str | Unset
        if isinstance(self.recurrence_rule, Unset):
            recurrence_rule = UNSET
        else:
            recurrence_rule = self.recurrence_rule

        remind_before_minutes: int | None | Unset
        if isinstance(self.remind_before_minutes, Unset):
            remind_before_minutes = UNSET
        else:
            remind_before_minutes = self.remind_before_minutes

        room_ids: list[str] | None | Unset
        if isinstance(self.room_ids, Unset):
            room_ids = UNSET
        elif isinstance(self.room_ids, list):
            room_ids = []
            for room_ids_type_0_item_data in self.room_ids:
                room_ids_type_0_item = str(room_ids_type_0_item_data)
                room_ids.append(room_ids_type_0_item)


        else:
            room_ids = self.room_ids

        with_google_meet = self.with_google_meet

        meeting_provider: str | Unset = UNSET
        if not isinstance(self.meeting_provider, Unset):
            meeting_provider = self.meeting_provider


        calendar_id: None | str | Unset
        if isinstance(self.calendar_id, Unset):
            calendar_id = UNSET
        elif isinstance(self.calendar_id, UUID):
            calendar_id = str(self.calendar_id)
        else:
            calendar_id = self.calendar_id

        scope: str | Unset = UNSET
        if not isinstance(self.scope, Unset):
            scope = self.scope


        occurrence_start: None | str | Unset
        if isinstance(self.occurrence_start, Unset):
            occurrence_start = UNSET
        elif isinstance(self.occurrence_start, datetime.datetime):
            occurrence_start = self.occurrence_start.isoformat()
        else:
            occurrence_start = self.occurrence_start


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "title": title,
            "startAt": start_at,
            "endAt": end_at,
            "eventType": event_type,
        })
        if description is not UNSET:
            field_dict["description"] = description
        if location is not UNSET:
            field_dict["location"] = location
        if all_day is not UNSET:
            field_dict["allDay"] = all_day
        if recurrence_rule is not UNSET:
            field_dict["recurrenceRule"] = recurrence_rule
        if remind_before_minutes is not UNSET:
            field_dict["remindBeforeMinutes"] = remind_before_minutes
        if room_ids is not UNSET:
            field_dict["roomIds"] = room_ids
        if with_google_meet is not UNSET:
            field_dict["withGoogleMeet"] = with_google_meet
        if meeting_provider is not UNSET:
            field_dict["meetingProvider"] = meeting_provider
        if calendar_id is not UNSET:
            field_dict["calendarId"] = calendar_id
        if scope is not UNSET:
            field_dict["scope"] = scope
        if occurrence_start is not UNSET:
            field_dict["occurrenceStart"] = occurrence_start

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_title(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        title = _parse_title(d.pop("title"))


        start_at = datetime.datetime.fromisoformat(d.pop("startAt"))




        end_at = datetime.datetime.fromisoformat(d.pop("endAt"))




        event_type = check_update_event_request_event_type(d.pop("eventType"))




        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        def _parse_location(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        location = _parse_location(d.pop("location", UNSET))


        all_day = d.pop("allDay", UNSET)

        def _parse_recurrence_rule(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        recurrence_rule = _parse_recurrence_rule(d.pop("recurrenceRule", UNSET))


        def _parse_remind_before_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        remind_before_minutes = _parse_remind_before_minutes(d.pop("remindBeforeMinutes", UNSET))


        def _parse_room_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                room_ids_type_0 = []
                _room_ids_type_0 = data
                for room_ids_type_0_item_data in (_room_ids_type_0):
                    room_ids_type_0_item = UUID(room_ids_type_0_item_data)



                    room_ids_type_0.append(room_ids_type_0_item)

                return room_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        room_ids = _parse_room_ids(d.pop("roomIds", UNSET))


        with_google_meet = d.pop("withGoogleMeet", UNSET)

        _meeting_provider = d.pop("meetingProvider", UNSET)
        meeting_provider: UpdateEventRequestMeetingProvider | Unset
        if isinstance(_meeting_provider,  Unset):
            meeting_provider = UNSET
        else:
            meeting_provider = check_update_event_request_meeting_provider(_meeting_provider)




        def _parse_calendar_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                calendar_id_type_0 = UUID(data)



                return calendar_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        calendar_id = _parse_calendar_id(d.pop("calendarId", UNSET))


        _scope = d.pop("scope", UNSET)
        scope: UpdateEventRequestScope | Unset
        if isinstance(_scope,  Unset):
            scope = UNSET
        else:
            scope = check_update_event_request_scope(_scope)




        def _parse_occurrence_start(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                occurrence_start_type_0 = datetime.datetime.fromisoformat(data)



                return occurrence_start_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        occurrence_start = _parse_occurrence_start(d.pop("occurrenceStart", UNSET))


        update_event_request = cls(
            title=title,
            start_at=start_at,
            end_at=end_at,
            event_type=event_type,
            description=description,
            location=location,
            all_day=all_day,
            recurrence_rule=recurrence_rule,
            remind_before_minutes=remind_before_minutes,
            room_ids=room_ids,
            with_google_meet=with_google_meet,
            meeting_provider=meeting_provider,
            calendar_id=calendar_id,
            scope=scope,
            occurrence_start=occurrence_start,
        )

        return update_event_request

