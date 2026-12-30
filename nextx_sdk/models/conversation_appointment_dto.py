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
  from ..models.conversation_appointment_reminder_dto import ConversationAppointmentReminderDto





T = TypeVar("T", bound="ConversationAppointmentDto")



@_attrs_define
class ConversationAppointmentDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    conversation_id: UUID | Unset = UNSET
    """ Id hội thoại """
    crm_appointment_id: None | Unset | UUID = UNSET
    """ Id lịch hẹn tương ứng trong CRM """
    title: None | str | Unset = UNSET
    """ Tiêu đề """
    start_at: datetime.datetime | Unset = UNSET
    """ Thời điểm bắt đầu """
    end_at: datetime.datetime | Unset = UNSET
    """ Thời điểm kết thúc """
    location_type: None | str | Unset = UNSET
    """ Hình thức gặp """
    location: None | str | Unset = UNSET
    """ Địa điểm """
    meeting_url: None | str | Unset = UNSET
    """ Đường dẫn phòng họp """
    note: None | str | Unset = UNSET
    """ Ghi chú """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    zalo_reminder_id: None | str | Unset = UNSET
    """ Mã nhắc hẹn trên Zalo """
    zalo_reminder_error: None | str | Unset = UNSET
    """ Lỗi khi tạo nhắc hẹn trên Zalo """
    confirmation_message_id: None | Unset | UUID = UNSET
    """ Id tin nhắn xác nhận lịch """
    remind_offsets_minutes: list[int] | None | Unset = UNSET
    """ Nhắc trước bao nhiêu phút """
    reminders: list[ConversationAppointmentReminderDto] | None | Unset = UNSET
    """ Các lần nhắc """
    accepted_count: int | Unset = UNSET
    """ Số người nhận lời """
    rejected_count: int | Unset = UNSET
    """ Số người từ chối """
    created_by: UUID | Unset = UNSET
    """ Id người tạo """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    warnings: list[str] | None | Unset = UNSET
    """ Các cảnh báo """





    def to_dict(self) -> dict[str, Any]:
        from ..models.conversation_appointment_reminder_dto import ConversationAppointmentReminderDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        conversation_id: str | Unset = UNSET
        if not isinstance(self.conversation_id, Unset):
            conversation_id = str(self.conversation_id)

        crm_appointment_id: None | str | Unset
        if isinstance(self.crm_appointment_id, Unset):
            crm_appointment_id = UNSET
        elif isinstance(self.crm_appointment_id, UUID):
            crm_appointment_id = str(self.crm_appointment_id)
        else:
            crm_appointment_id = self.crm_appointment_id

        title: None | str | Unset
        if isinstance(self.title, Unset):
            title = UNSET
        else:
            title = self.title

        start_at: str | Unset = UNSET
        if not isinstance(self.start_at, Unset):
            start_at = self.start_at.isoformat()

        end_at: str | Unset = UNSET
        if not isinstance(self.end_at, Unset):
            end_at = self.end_at.isoformat()

        location_type: None | str | Unset
        if isinstance(self.location_type, Unset):
            location_type = UNSET
        else:
            location_type = self.location_type

        location: None | str | Unset
        if isinstance(self.location, Unset):
            location = UNSET
        else:
            location = self.location

        meeting_url: None | str | Unset
        if isinstance(self.meeting_url, Unset):
            meeting_url = UNSET
        else:
            meeting_url = self.meeting_url

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        zalo_reminder_id: None | str | Unset
        if isinstance(self.zalo_reminder_id, Unset):
            zalo_reminder_id = UNSET
        else:
            zalo_reminder_id = self.zalo_reminder_id

        zalo_reminder_error: None | str | Unset
        if isinstance(self.zalo_reminder_error, Unset):
            zalo_reminder_error = UNSET
        else:
            zalo_reminder_error = self.zalo_reminder_error

        confirmation_message_id: None | str | Unset
        if isinstance(self.confirmation_message_id, Unset):
            confirmation_message_id = UNSET
        elif isinstance(self.confirmation_message_id, UUID):
            confirmation_message_id = str(self.confirmation_message_id)
        else:
            confirmation_message_id = self.confirmation_message_id

        remind_offsets_minutes: list[int] | None | Unset
        if isinstance(self.remind_offsets_minutes, Unset):
            remind_offsets_minutes = UNSET
        elif isinstance(self.remind_offsets_minutes, list):
            remind_offsets_minutes = self.remind_offsets_minutes


        else:
            remind_offsets_minutes = self.remind_offsets_minutes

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

        accepted_count = self.accepted_count

        rejected_count = self.rejected_count

        created_by: str | Unset = UNSET
        if not isinstance(self.created_by, Unset):
            created_by = str(self.created_by)

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        warnings: list[str] | None | Unset
        if isinstance(self.warnings, Unset):
            warnings = UNSET
        elif isinstance(self.warnings, list):
            warnings = self.warnings


        else:
            warnings = self.warnings


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if conversation_id is not UNSET:
            field_dict["conversationId"] = conversation_id
        if crm_appointment_id is not UNSET:
            field_dict["crmAppointmentId"] = crm_appointment_id
        if title is not UNSET:
            field_dict["title"] = title
        if start_at is not UNSET:
            field_dict["startAt"] = start_at
        if end_at is not UNSET:
            field_dict["endAt"] = end_at
        if location_type is not UNSET:
            field_dict["locationType"] = location_type
        if location is not UNSET:
            field_dict["location"] = location
        if meeting_url is not UNSET:
            field_dict["meetingUrl"] = meeting_url
        if note is not UNSET:
            field_dict["note"] = note
        if status is not UNSET:
            field_dict["status"] = status
        if zalo_reminder_id is not UNSET:
            field_dict["zaloReminderId"] = zalo_reminder_id
        if zalo_reminder_error is not UNSET:
            field_dict["zaloReminderError"] = zalo_reminder_error
        if confirmation_message_id is not UNSET:
            field_dict["confirmationMessageId"] = confirmation_message_id
        if remind_offsets_minutes is not UNSET:
            field_dict["remindOffsetsMinutes"] = remind_offsets_minutes
        if reminders is not UNSET:
            field_dict["reminders"] = reminders
        if accepted_count is not UNSET:
            field_dict["acceptedCount"] = accepted_count
        if rejected_count is not UNSET:
            field_dict["rejectedCount"] = rejected_count
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if warnings is not UNSET:
            field_dict["warnings"] = warnings

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.conversation_appointment_reminder_dto import ConversationAppointmentReminderDto # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        _conversation_id = d.pop("conversationId", UNSET)
        conversation_id: UUID | Unset
        if isinstance(_conversation_id,  Unset):
            conversation_id = UNSET
        else:
            conversation_id = UUID(_conversation_id)




        def _parse_crm_appointment_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                crm_appointment_id_type_0 = UUID(data)



                return crm_appointment_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        crm_appointment_id = _parse_crm_appointment_id(d.pop("crmAppointmentId", UNSET))


        def _parse_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        title = _parse_title(d.pop("title", UNSET))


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




        def _parse_location_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        location_type = _parse_location_type(d.pop("locationType", UNSET))


        def _parse_location(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        location = _parse_location(d.pop("location", UNSET))


        def _parse_meeting_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        meeting_url = _parse_meeting_url(d.pop("meetingUrl", UNSET))


        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_zalo_reminder_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        zalo_reminder_id = _parse_zalo_reminder_id(d.pop("zaloReminderId", UNSET))


        def _parse_zalo_reminder_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        zalo_reminder_error = _parse_zalo_reminder_error(d.pop("zaloReminderError", UNSET))


        def _parse_confirmation_message_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                confirmation_message_id_type_0 = UUID(data)



                return confirmation_message_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        confirmation_message_id = _parse_confirmation_message_id(d.pop("confirmationMessageId", UNSET))


        def _parse_remind_offsets_minutes(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                remind_offsets_minutes_type_0 = cast(list[int], data)

                return remind_offsets_minutes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        remind_offsets_minutes = _parse_remind_offsets_minutes(d.pop("remindOffsetsMinutes", UNSET))


        def _parse_reminders(data: object) -> list[ConversationAppointmentReminderDto] | None | Unset:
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
                    reminders_type_0_item = ConversationAppointmentReminderDto.from_dict(reminders_type_0_item_data)



                    reminders_type_0.append(reminders_type_0_item)

                return reminders_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ConversationAppointmentReminderDto] | None | Unset, data)

        reminders = _parse_reminders(d.pop("reminders", UNSET))


        accepted_count = d.pop("acceptedCount", UNSET)

        rejected_count = d.pop("rejectedCount", UNSET)

        _created_by = d.pop("createdBy", UNSET)
        created_by: UUID | Unset
        if isinstance(_created_by,  Unset):
            created_by = UNSET
        else:
            created_by = UUID(_created_by)




        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        def _parse_warnings(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                warnings_type_0 = cast(list[str], data)

                return warnings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        warnings = _parse_warnings(d.pop("warnings", UNSET))


        conversation_appointment_dto = cls(
            id=id,
            conversation_id=conversation_id,
            crm_appointment_id=crm_appointment_id,
            title=title,
            start_at=start_at,
            end_at=end_at,
            location_type=location_type,
            location=location,
            meeting_url=meeting_url,
            note=note,
            status=status,
            zalo_reminder_id=zalo_reminder_id,
            zalo_reminder_error=zalo_reminder_error,
            confirmation_message_id=confirmation_message_id,
            remind_offsets_minutes=remind_offsets_minutes,
            reminders=reminders,
            accepted_count=accepted_count,
            rejected_count=rejected_count,
            created_by=created_by,
            created_at=created_at,
            warnings=warnings,
        )

        return conversation_appointment_dto

