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
  from ..models.appointment_guest_request import AppointmentGuestRequest
  from ..models.create_appointment_follow_up_request import CreateAppointmentFollowUpRequest
  from ..models.create_appointment_request_custom_fields_type_0 import CreateAppointmentRequestCustomFieldsType0





T = TypeVar("T", bound="CreateAppointmentRequest")



@_attrs_define
class CreateAppointmentRequest:
    

    title: None | str
    """ Tiêu đề """
    appointment_type: None | str
    """ Loại lịch hẹn; nhiều giá trị cách nhau bằng dấu phẩy """
    start_time: datetime.datetime
    """ Giờ bắt đầu """
    end_time: datetime.datetime
    """ Giờ kết thúc """
    contact_id: None | Unset | UUID = UNSET
    """ Id khách hàng trong CRM """
    location: None | str | Unset = UNSET
    """ Địa điểm """
    location_type: None | str | Unset = UNSET
    """ Hình thức gặp """
    reminder_minutes: int | Unset = UNSET
    """ Nhắc trước bao nhiêu phút """
    attendee_ids: list[UUID] | None | Unset = UNSET
    """ Id những người tham dự """
    assignee_id: None | Unset | UUID = UNSET
    """ Id người được giao """
    custom_fields: CreateAppointmentRequestCustomFieldsType0 | None | Unset = UNSET
    """ Giá trị các trường tuỳ chỉnh, dạng mã trường và giá trị """
    follow_ups: list[CreateAppointmentFollowUpRequest] | None | Unset = UNSET
    """ Các lịch hẹn nhắc lại tạo kèm """
    guests: list[AppointmentGuestRequest] | None | Unset = UNSET
    """ Khách mời """
    send_invites: bool | Unset = UNSET
    """ `true` để gửi thư mời """
    rrule: None | str | Unset = UNSET
    """ Luật lặp theo chuẩn iCalendar, ví dụ `FREQ=WEEKLY;BYDAY=MO` """
    rrule_until: datetime.datetime | None | Unset = UNSET
    """ Lặp đến thời điểm """
    online_meeting: bool | Unset = UNSET
    """ `true` để tạo phòng họp trực tuyến """
    branch_id: None | Unset | UUID = UNSET
    """ Id chi nhánh """





    def to_dict(self) -> dict[str, Any]:
        from ..models.appointment_guest_request import AppointmentGuestRequest # noqa: PLC0415
        from ..models.create_appointment_follow_up_request import CreateAppointmentFollowUpRequest # noqa: PLC0415
        from ..models.create_appointment_request_custom_fields_type_0 import CreateAppointmentRequestCustomFieldsType0 # noqa: PLC0415
        title: None | str
        title = self.title

        appointment_type: None | str
        appointment_type = self.appointment_type

        start_time = self.start_time.isoformat()

        end_time = self.end_time.isoformat()

        contact_id: None | str | Unset
        if isinstance(self.contact_id, Unset):
            contact_id = UNSET
        elif isinstance(self.contact_id, UUID):
            contact_id = str(self.contact_id)
        else:
            contact_id = self.contact_id

        location: None | str | Unset
        if isinstance(self.location, Unset):
            location = UNSET
        else:
            location = self.location

        location_type: None | str | Unset
        if isinstance(self.location_type, Unset):
            location_type = UNSET
        else:
            location_type = self.location_type

        reminder_minutes = self.reminder_minutes

        attendee_ids: list[str] | None | Unset
        if isinstance(self.attendee_ids, Unset):
            attendee_ids = UNSET
        elif isinstance(self.attendee_ids, list):
            attendee_ids = []
            for attendee_ids_type_0_item_data in self.attendee_ids:
                attendee_ids_type_0_item = str(attendee_ids_type_0_item_data)
                attendee_ids.append(attendee_ids_type_0_item)


        else:
            attendee_ids = self.attendee_ids

        assignee_id: None | str | Unset
        if isinstance(self.assignee_id, Unset):
            assignee_id = UNSET
        elif isinstance(self.assignee_id, UUID):
            assignee_id = str(self.assignee_id)
        else:
            assignee_id = self.assignee_id

        custom_fields: dict[str, Any] | None | Unset
        if isinstance(self.custom_fields, Unset):
            custom_fields = UNSET
        elif isinstance(self.custom_fields, CreateAppointmentRequestCustomFieldsType0):
            custom_fields = self.custom_fields.to_dict()
        else:
            custom_fields = self.custom_fields

        follow_ups: list[dict[str, Any]] | None | Unset
        if isinstance(self.follow_ups, Unset):
            follow_ups = UNSET
        elif isinstance(self.follow_ups, list):
            follow_ups = []
            for follow_ups_type_0_item_data in self.follow_ups:
                follow_ups_type_0_item = follow_ups_type_0_item_data.to_dict()
                follow_ups.append(follow_ups_type_0_item)


        else:
            follow_ups = self.follow_ups

        guests: list[dict[str, Any]] | None | Unset
        if isinstance(self.guests, Unset):
            guests = UNSET
        elif isinstance(self.guests, list):
            guests = []
            for guests_type_0_item_data in self.guests:
                guests_type_0_item = guests_type_0_item_data.to_dict()
                guests.append(guests_type_0_item)


        else:
            guests = self.guests

        send_invites = self.send_invites

        rrule: None | str | Unset
        if isinstance(self.rrule, Unset):
            rrule = UNSET
        else:
            rrule = self.rrule

        rrule_until: None | str | Unset
        if isinstance(self.rrule_until, Unset):
            rrule_until = UNSET
        elif isinstance(self.rrule_until, datetime.datetime):
            rrule_until = self.rrule_until.isoformat()
        else:
            rrule_until = self.rrule_until

        online_meeting = self.online_meeting

        branch_id: None | str | Unset
        if isinstance(self.branch_id, Unset):
            branch_id = UNSET
        elif isinstance(self.branch_id, UUID):
            branch_id = str(self.branch_id)
        else:
            branch_id = self.branch_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "title": title,
            "appointmentType": appointment_type,
            "startTime": start_time,
            "endTime": end_time,
        })
        if contact_id is not UNSET:
            field_dict["contactId"] = contact_id
        if location is not UNSET:
            field_dict["location"] = location
        if location_type is not UNSET:
            field_dict["locationType"] = location_type
        if reminder_minutes is not UNSET:
            field_dict["reminderMinutes"] = reminder_minutes
        if attendee_ids is not UNSET:
            field_dict["attendeeIds"] = attendee_ids
        if assignee_id is not UNSET:
            field_dict["assigneeId"] = assignee_id
        if custom_fields is not UNSET:
            field_dict["customFields"] = custom_fields
        if follow_ups is not UNSET:
            field_dict["followUps"] = follow_ups
        if guests is not UNSET:
            field_dict["guests"] = guests
        if send_invites is not UNSET:
            field_dict["sendInvites"] = send_invites
        if rrule is not UNSET:
            field_dict["rrule"] = rrule
        if rrule_until is not UNSET:
            field_dict["rruleUntil"] = rrule_until
        if online_meeting is not UNSET:
            field_dict["onlineMeeting"] = online_meeting
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.appointment_guest_request import AppointmentGuestRequest # noqa: PLC0415
        from ..models.create_appointment_follow_up_request import CreateAppointmentFollowUpRequest # noqa: PLC0415
        from ..models.create_appointment_request_custom_fields_type_0 import CreateAppointmentRequestCustomFieldsType0 # noqa: PLC0415
        d = dict(src_dict)
        def _parse_title(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        title = _parse_title(d.pop("title"))


        def _parse_appointment_type(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        appointment_type = _parse_appointment_type(d.pop("appointmentType"))


        start_time = datetime.datetime.fromisoformat(d.pop("startTime"))




        end_time = datetime.datetime.fromisoformat(d.pop("endTime"))




        def _parse_contact_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                contact_id_type_0 = UUID(data)



                return contact_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        contact_id = _parse_contact_id(d.pop("contactId", UNSET))


        def _parse_location(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        location = _parse_location(d.pop("location", UNSET))


        def _parse_location_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        location_type = _parse_location_type(d.pop("locationType", UNSET))


        reminder_minutes = d.pop("reminderMinutes", UNSET)

        def _parse_attendee_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                attendee_ids_type_0 = []
                _attendee_ids_type_0 = data
                for attendee_ids_type_0_item_data in (_attendee_ids_type_0):
                    attendee_ids_type_0_item = UUID(attendee_ids_type_0_item_data)



                    attendee_ids_type_0.append(attendee_ids_type_0_item)

                return attendee_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        attendee_ids = _parse_attendee_ids(d.pop("attendeeIds", UNSET))


        def _parse_assignee_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                assignee_id_type_0 = UUID(data)



                return assignee_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        assignee_id = _parse_assignee_id(d.pop("assigneeId", UNSET))


        def _parse_custom_fields(data: object) -> CreateAppointmentRequestCustomFieldsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                custom_fields_type_0 = CreateAppointmentRequestCustomFieldsType0.from_dict(data)



                return custom_fields_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateAppointmentRequestCustomFieldsType0 | None | Unset, data)

        custom_fields = _parse_custom_fields(d.pop("customFields", UNSET))


        def _parse_follow_ups(data: object) -> list[CreateAppointmentFollowUpRequest] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                follow_ups_type_0 = []
                _follow_ups_type_0 = data
                for follow_ups_type_0_item_data in (_follow_ups_type_0):
                    follow_ups_type_0_item = CreateAppointmentFollowUpRequest.from_dict(follow_ups_type_0_item_data)



                    follow_ups_type_0.append(follow_ups_type_0_item)

                return follow_ups_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CreateAppointmentFollowUpRequest] | None | Unset, data)

        follow_ups = _parse_follow_ups(d.pop("followUps", UNSET))


        def _parse_guests(data: object) -> list[AppointmentGuestRequest] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                guests_type_0 = []
                _guests_type_0 = data
                for guests_type_0_item_data in (_guests_type_0):
                    guests_type_0_item = AppointmentGuestRequest.from_dict(guests_type_0_item_data)



                    guests_type_0.append(guests_type_0_item)

                return guests_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AppointmentGuestRequest] | None | Unset, data)

        guests = _parse_guests(d.pop("guests", UNSET))


        send_invites = d.pop("sendInvites", UNSET)

        def _parse_rrule(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rrule = _parse_rrule(d.pop("rrule", UNSET))


        def _parse_rrule_until(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                rrule_until_type_0 = datetime.datetime.fromisoformat(data)



                return rrule_until_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        rrule_until = _parse_rrule_until(d.pop("rruleUntil", UNSET))


        online_meeting = d.pop("onlineMeeting", UNSET)

        def _parse_branch_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                branch_id_type_0 = UUID(data)



                return branch_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        branch_id = _parse_branch_id(d.pop("branchId", UNSET))


        create_appointment_request = cls(
            title=title,
            appointment_type=appointment_type,
            start_time=start_time,
            end_time=end_time,
            contact_id=contact_id,
            location=location,
            location_type=location_type,
            reminder_minutes=reminder_minutes,
            attendee_ids=attendee_ids,
            assignee_id=assignee_id,
            custom_fields=custom_fields,
            follow_ups=follow_ups,
            guests=guests,
            send_invites=send_invites,
            rrule=rrule,
            rrule_until=rrule_until,
            online_meeting=online_meeting,
            branch_id=branch_id,
        )

        return create_appointment_request

