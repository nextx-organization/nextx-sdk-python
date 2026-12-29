from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.event_attendee_dto import EventAttendeeDto
  from ..models.event_reminder_dto import EventReminderDto
  from ..models.event_room_dto import EventRoomDto
  from ..models.event_time_proposal_dto import EventTimeProposalDto





T = TypeVar("T", bound="EventDto")



@_attrs_define
class EventDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    title: None | str | Unset = UNSET
    """ Tiêu đề """
    description: None | str | Unset = UNSET
    """ Mô tả """
    location: None | str | Unset = UNSET
    """ Địa điểm """
    start_at: datetime.datetime | Unset = UNSET
    """ Thời điểm bắt đầu """
    end_at: datetime.datetime | Unset = UNSET
    """ Thời điểm kết thúc """
    all_day: bool | Unset = UNSET
    """ Việc hoặc lịch cả ngày, không có giờ """
    event_type: None | str | Unset = UNSET
    """ Loại lịch """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    organizer_id: UUID | Unset = UNSET
    """ Id người tổ chức """
    calendar_id: UUID | Unset = UNSET
    """ Id lịch """
    recurrence_rule: None | str | Unset = UNSET
    """ Luật lặp theo chuẩn iCalendar, ví dụ `FREQ=WEEKLY;BYDAY=MO` """
    remind_before_minutes: int | None | Unset = UNSET
    """ Nhắc trước bao nhiêu phút """
    meeting_provider: None | str | Unset = UNSET
    """ Nền tảng họp trực tuyến """
    meeting_url: None | str | Unset = UNSET
    """ Đường dẫn phòng họp """
    chat_channel_id: None | Unset | UUID = UNSET
    """ Id nhóm chat nội bộ gắn với lịch """
    rooms: list[EventRoomDto] | None | Unset = UNSET
    """ Các phòng họp """
    attendees: list[EventAttendeeDto] | None | Unset = UNSET
    """ Người tham dự """
    synced_with_google: bool | Unset = UNSET
    """ Đã đồng bộ với Google """
    push_pending: bool | Unset = UNSET
    push_error_key: None | str | Unset = UNSET
    meeting_removal_pending: bool | Unset = UNSET
    from_personal_calendar: bool | Unset = UNSET
    """ Đến từ lịch cá nhân """
    reminders: list[EventReminderDto] | None | Unset = UNSET
    """ Các lần nhắc """
    time_proposals: list[EventTimeProposalDto] | None | Unset = UNSET
    """ Các đề xuất đổi giờ """





    def to_dict(self) -> dict[str, Any]:
        from ..models.event_attendee_dto import EventAttendeeDto # noqa: PLC0415
        from ..models.event_reminder_dto import EventReminderDto # noqa: PLC0415
        from ..models.event_room_dto import EventRoomDto # noqa: PLC0415
        from ..models.event_time_proposal_dto import EventTimeProposalDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        title: None | str | Unset
        if isinstance(self.title, Unset):
            title = UNSET
        else:
            title = self.title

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

        start_at: str | Unset = UNSET
        if not isinstance(self.start_at, Unset):
            start_at = self.start_at.isoformat()

        end_at: str | Unset = UNSET
        if not isinstance(self.end_at, Unset):
            end_at = self.end_at.isoformat()

        all_day = self.all_day

        event_type: None | str | Unset
        if isinstance(self.event_type, Unset):
            event_type = UNSET
        else:
            event_type = self.event_type

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        organizer_id: str | Unset = UNSET
        if not isinstance(self.organizer_id, Unset):
            organizer_id = str(self.organizer_id)

        calendar_id: str | Unset = UNSET
        if not isinstance(self.calendar_id, Unset):
            calendar_id = str(self.calendar_id)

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

        meeting_provider: None | str | Unset
        if isinstance(self.meeting_provider, Unset):
            meeting_provider = UNSET
        else:
            meeting_provider = self.meeting_provider

        meeting_url: None | str | Unset
        if isinstance(self.meeting_url, Unset):
            meeting_url = UNSET
        else:
            meeting_url = self.meeting_url

        chat_channel_id: None | str | Unset
        if isinstance(self.chat_channel_id, Unset):
            chat_channel_id = UNSET
        elif isinstance(self.chat_channel_id, UUID):
            chat_channel_id = str(self.chat_channel_id)
        else:
            chat_channel_id = self.chat_channel_id

        rooms: list[dict[str, Any]] | None | Unset
        if isinstance(self.rooms, Unset):
            rooms = UNSET
        elif isinstance(self.rooms, list):
            rooms = []
            for rooms_type_0_item_data in self.rooms:
                rooms_type_0_item = rooms_type_0_item_data.to_dict()
                rooms.append(rooms_type_0_item)


        else:
            rooms = self.rooms

        attendees: list[dict[str, Any]] | None | Unset
        if isinstance(self.attendees, Unset):
            attendees = UNSET
        elif isinstance(self.attendees, list):
            attendees = []
            for attendees_type_0_item_data in self.attendees:
                attendees_type_0_item = attendees_type_0_item_data.to_dict()
                attendees.append(attendees_type_0_item)


        else:
            attendees = self.attendees

        synced_with_google = self.synced_with_google

        push_pending = self.push_pending

        push_error_key: None | str | Unset
        if isinstance(self.push_error_key, Unset):
            push_error_key = UNSET
        else:
            push_error_key = self.push_error_key

        meeting_removal_pending = self.meeting_removal_pending

        from_personal_calendar = self.from_personal_calendar

        reminders: list[dict[str, Any]] | None | Unset
        if isinstance(self.reminders, Unset):
            reminders = UNSET
        elif isinstance(self.reminders, list):
            reminders = []
            for reminders_type_0_item_data in self.reminders:
                reminders_type_0_item = reminders_type_0_item_data.to_dict()
                reminders.append(reminders_type_0_item)


        else:
            reminders = self.reminders

        time_proposals: list[dict[str, Any]] | None | Unset
        if isinstance(self.time_proposals, Unset):
            time_proposals = UNSET
        elif isinstance(self.time_proposals, list):
            time_proposals = []
            for time_proposals_type_0_item_data in self.time_proposals:
                time_proposals_type_0_item = time_proposals_type_0_item_data.to_dict()
                time_proposals.append(time_proposals_type_0_item)


        else:
            time_proposals = self.time_proposals


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if title is not UNSET:
            field_dict["title"] = title
        if description is not UNSET:
            field_dict["description"] = description
        if location is not UNSET:
            field_dict["location"] = location
        if start_at is not UNSET:
            field_dict["startAt"] = start_at
        if end_at is not UNSET:
            field_dict["endAt"] = end_at
        if all_day is not UNSET:
            field_dict["allDay"] = all_day
        if event_type is not UNSET:
            field_dict["eventType"] = event_type
        if status is not UNSET:
            field_dict["status"] = status
        if organizer_id is not UNSET:
            field_dict["organizerId"] = organizer_id
        if calendar_id is not UNSET:
            field_dict["calendarId"] = calendar_id
        if recurrence_rule is not UNSET:
            field_dict["recurrenceRule"] = recurrence_rule
        if remind_before_minutes is not UNSET:
            field_dict["remindBeforeMinutes"] = remind_before_minutes
        if meeting_provider is not UNSET:
            field_dict["meetingProvider"] = meeting_provider
        if meeting_url is not UNSET:
            field_dict["meetingUrl"] = meeting_url
        if chat_channel_id is not UNSET:
            field_dict["chatChannelId"] = chat_channel_id
        if rooms is not UNSET:
            field_dict["rooms"] = rooms
        if attendees is not UNSET:
            field_dict["attendees"] = attendees
        if synced_with_google is not UNSET:
            field_dict["syncedWithGoogle"] = synced_with_google
        if push_pending is not UNSET:
            field_dict["pushPending"] = push_pending
        if push_error_key is not UNSET:
            field_dict["pushErrorKey"] = push_error_key
        if meeting_removal_pending is not UNSET:
            field_dict["meetingRemovalPending"] = meeting_removal_pending
        if from_personal_calendar is not UNSET:
            field_dict["fromPersonalCalendar"] = from_personal_calendar
        if reminders is not UNSET:
            field_dict["reminders"] = reminders
        if time_proposals is not UNSET:
            field_dict["timeProposals"] = time_proposals

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.event_attendee_dto import EventAttendeeDto # noqa: PLC0415
        from ..models.event_reminder_dto import EventReminderDto # noqa: PLC0415
        from ..models.event_room_dto import EventRoomDto # noqa: PLC0415
        from ..models.event_time_proposal_dto import EventTimeProposalDto # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        title = _parse_title(d.pop("title", UNSET))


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


        _start_at = d.pop("startAt", UNSET)
        start_at: datetime.datetime | Unset
        if isinstance(_start_at,  Unset):
            start_at = UNSET
        else:
            start_at = datetime.datetime.fromisoformat(_start_at)




        _end_at = d.pop("endAt", UNSET)
        end_at: datetime.datetime | Unset
        if isinstance(_end_at,  Unset):
            end_at = UNSET
        else:
            end_at = datetime.datetime.fromisoformat(_end_at)




        all_day = d.pop("allDay", UNSET)

        def _parse_event_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        event_type = _parse_event_type(d.pop("eventType", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        _organizer_id = d.pop("organizerId", UNSET)
        organizer_id: UUID | Unset
        if isinstance(_organizer_id,  Unset):
            organizer_id = UNSET
        else:
            organizer_id = UUID(_organizer_id)




        _calendar_id = d.pop("calendarId", UNSET)
        calendar_id: UUID | Unset
        if isinstance(_calendar_id,  Unset):
            calendar_id = UNSET
        else:
            calendar_id = UUID(_calendar_id)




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


        def _parse_meeting_provider(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        meeting_provider = _parse_meeting_provider(d.pop("meetingProvider", UNSET))


        def _parse_meeting_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        meeting_url = _parse_meeting_url(d.pop("meetingUrl", UNSET))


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


        def _parse_rooms(data: object) -> list[EventRoomDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                rooms_type_0 = []
                _rooms_type_0 = data
                for rooms_type_0_item_data in (_rooms_type_0):
                    rooms_type_0_item = EventRoomDto.from_dict(rooms_type_0_item_data)



                    rooms_type_0.append(rooms_type_0_item)

                return rooms_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[EventRoomDto] | None | Unset, data)

        rooms = _parse_rooms(d.pop("rooms", UNSET))


        def _parse_attendees(data: object) -> list[EventAttendeeDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                attendees_type_0 = []
                _attendees_type_0 = data
                for attendees_type_0_item_data in (_attendees_type_0):
                    attendees_type_0_item = EventAttendeeDto.from_dict(attendees_type_0_item_data)



                    attendees_type_0.append(attendees_type_0_item)

                return attendees_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[EventAttendeeDto] | None | Unset, data)

        attendees = _parse_attendees(d.pop("attendees", UNSET))


        synced_with_google = d.pop("syncedWithGoogle", UNSET)

        push_pending = d.pop("pushPending", UNSET)

        def _parse_push_error_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        push_error_key = _parse_push_error_key(d.pop("pushErrorKey", UNSET))


        meeting_removal_pending = d.pop("meetingRemovalPending", UNSET)

        from_personal_calendar = d.pop("fromPersonalCalendar", UNSET)

        def _parse_reminders(data: object) -> list[EventReminderDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                reminders_type_0 = []
                _reminders_type_0 = data
                for reminders_type_0_item_data in (_reminders_type_0):
                    reminders_type_0_item = EventReminderDto.from_dict(reminders_type_0_item_data)



                    reminders_type_0.append(reminders_type_0_item)

                return reminders_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[EventReminderDto] | None | Unset, data)

        reminders = _parse_reminders(d.pop("reminders", UNSET))


        def _parse_time_proposals(data: object) -> list[EventTimeProposalDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                time_proposals_type_0 = []
                _time_proposals_type_0 = data
                for time_proposals_type_0_item_data in (_time_proposals_type_0):
                    time_proposals_type_0_item = EventTimeProposalDto.from_dict(time_proposals_type_0_item_data)



                    time_proposals_type_0.append(time_proposals_type_0_item)

                return time_proposals_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[EventTimeProposalDto] | None | Unset, data)

        time_proposals = _parse_time_proposals(d.pop("timeProposals", UNSET))


        event_dto = cls(
            id=id,
            title=title,
            description=description,
            location=location,
            start_at=start_at,
            end_at=end_at,
            all_day=all_day,
            event_type=event_type,
            status=status,
            organizer_id=organizer_id,
            calendar_id=calendar_id,
            recurrence_rule=recurrence_rule,
            remind_before_minutes=remind_before_minutes,
            meeting_provider=meeting_provider,
            meeting_url=meeting_url,
            chat_channel_id=chat_channel_id,
            rooms=rooms,
            attendees=attendees,
            synced_with_google=synced_with_google,
            push_pending=push_pending,
            push_error_key=push_error_key,
            meeting_removal_pending=meeting_removal_pending,
            from_personal_calendar=from_personal_calendar,
            reminders=reminders,
            time_proposals=time_proposals,
        )

        return event_dto

