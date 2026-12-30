from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_event_request_event_type import check_create_event_request_event_type
from ..models.create_event_request_event_type import CreateEventRequestEventType
from ..models.create_event_request_meeting_provider import check_create_event_request_meeting_provider
from ..models.create_event_request_meeting_provider import CreateEventRequestMeetingProvider
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="CreateEventRequest")



@_attrs_define
class CreateEventRequest:
    

    title: None | str
    """ Tiêu đề """
    start_at: datetime.datetime
    """ Thời điểm bắt đầu """
    end_at: datetime.datetime
    """ Thời điểm kết thúc """
    event_type: CreateEventRequestEventType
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
    attendee_user_ids: list[UUID] | None | Unset = UNSET
    """ Id tài khoản những người tham dự """
    guest_emails: list[str] | None | Unset = UNSET
    """ Email khách mời ngoài công ty """
    with_google_meet: bool | Unset = UNSET
    """ `true` để tạo phòng Google Meet """
    chat_channel_id: None | Unset | UUID = UNSET
    """ Id nhóm chat nội bộ gắn với lịch """
    meeting_provider: CreateEventRequestMeetingProvider | Unset = UNSET
    """ Nền tảng họp trực tuyến """
    calendar_id: None | Unset | UUID = UNSET
    """ Id lịch """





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

        attendee_user_ids: list[str] | None | Unset
        if isinstance(self.attendee_user_ids, Unset):
            attendee_user_ids = UNSET
        elif isinstance(self.attendee_user_ids, list):
            attendee_user_ids = []
            for attendee_user_ids_type_0_item_data in self.attendee_user_ids:
                attendee_user_ids_type_0_item = str(attendee_user_ids_type_0_item_data)
                attendee_user_ids.append(attendee_user_ids_type_0_item)


        else:
            attendee_user_ids = self.attendee_user_ids

        guest_emails: list[str] | None | Unset
        if isinstance(self.guest_emails, Unset):
            guest_emails = UNSET
        elif isinstance(self.guest_emails, list):
            guest_emails = self.guest_emails


        else:
            guest_emails = self.guest_emails

        with_google_meet = self.with_google_meet

        chat_channel_id: None | str | Unset
        if isinstance(self.chat_channel_id, Unset):
            chat_channel_id = UNSET
        elif isinstance(self.chat_channel_id, UUID):
            chat_channel_id = str(self.chat_channel_id)
        else:
            chat_channel_id = self.chat_channel_id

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
        if attendee_user_ids is not UNSET:
            field_dict["attendeeUserIds"] = attendee_user_ids
        if guest_emails is not UNSET:
            field_dict["guestEmails"] = guest_emails
        if with_google_meet is not UNSET:
            field_dict["withGoogleMeet"] = with_google_meet
        if chat_channel_id is not UNSET:
            field_dict["chatChannelId"] = chat_channel_id
        if meeting_provider is not UNSET:
            field_dict["meetingProvider"] = meeting_provider
        if calendar_id is not UNSET:
            field_dict["calendarId"] = calendar_id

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




        event_type = check_create_event_request_event_type(d.pop("eventType"))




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


        def _parse_attendee_user_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                attendee_user_ids_type_0 = []
                _attendee_user_ids_type_0 = data
                for attendee_user_ids_type_0_item_data in (_attendee_user_ids_type_0):
                    attendee_user_ids_type_0_item = UUID(attendee_user_ids_type_0_item_data)



                    attendee_user_ids_type_0.append(attendee_user_ids_type_0_item)

                return attendee_user_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        attendee_user_ids = _parse_attendee_user_ids(d.pop("attendeeUserIds", UNSET))


        def _parse_guest_emails(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                guest_emails_type_0 = cast(list[str], data)

                return guest_emails_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        guest_emails = _parse_guest_emails(d.pop("guestEmails", UNSET))


        with_google_meet = d.pop("withGoogleMeet", UNSET)

        def _parse_chat_channel_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                chat_channel_id_type_0 = UUID(data)



                return chat_channel_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        chat_channel_id = _parse_chat_channel_id(d.pop("chatChannelId", UNSET))


        _meeting_provider = d.pop("meetingProvider", UNSET)
        meeting_provider: CreateEventRequestMeetingProvider | Unset
        if isinstance(_meeting_provider,  Unset):
            meeting_provider = UNSET
        else:
            meeting_provider = check_create_event_request_meeting_provider(_meeting_provider)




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


        create_event_request = cls(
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
            attendee_user_ids=attendee_user_ids,
            guest_emails=guest_emails,
            with_google_meet=with_google_meet,
            chat_channel_id=chat_channel_id,
            meeting_provider=meeting_provider,
            calendar_id=calendar_id,
        )

        return create_event_request

