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
  from ..models.appointment_attendee_dto import AppointmentAttendeeDto
  from ..models.appointment_chain_item_dto import AppointmentChainItemDto
  from ..models.appointment_detail_dto_custom_fields_type_0 import AppointmentDetailDtoCustomFieldsType0





T = TypeVar("T", bound="AppointmentDetailDto")



@_attrs_define
class AppointmentDetailDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    title: None | str | Unset = UNSET
    """ Tiêu đề """
    appointment_type: None | str | Unset = UNSET
    """ Loại lịch hẹn; nhiều giá trị cách nhau bằng dấu phẩy """
    contact_id: None | Unset | UUID = UNSET
    """ Id khách hàng trong CRM """
    contact_name: None | str | Unset = UNSET
    """ Tên khách """
    start_time: datetime.datetime | Unset = UNSET
    """ Giờ bắt đầu """
    end_time: datetime.datetime | Unset = UNSET
    """ Giờ kết thúc """
    location: None | str | Unset = UNSET
    """ Địa điểm """
    location_type: None | str | Unset = UNSET
    """ Hình thức gặp """
    reminder_minutes: int | Unset = UNSET
    """ Nhắc trước bao nhiêu phút """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    attendees: list[AppointmentAttendeeDto] | None | Unset = UNSET
    """ Người tham dự """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    updated_at: datetime.datetime | Unset = UNSET
    """ Thời điểm cập nhật gần nhất """
    assignee_id: None | Unset | UUID = UNSET
    """ Id người được giao """
    assignee_name: None | str | Unset = UNSET
    """ Người phụ trách """
    source_id: None | Unset | UUID = UNSET
    """ Id nguồn """
    source_name: None | str | Unset = UNSET
    """ Tên nguồn """
    custom_fields: AppointmentDetailDtoCustomFieldsType0 | None | Unset = UNSET
    """ Giá trị các trường tuỳ chỉnh, dạng mã trường và giá trị """
    chain: list[AppointmentChainItemDto] | None | Unset = UNSET
    """ Chuỗi lịch hẹn liên quan """
    outcome_summary: None | str | Unset = UNSET
    """ Tóm tắt kết quả """
    outcome_next_step: None | str | Unset = UNSET
    """ Việc làm tiếp theo """
    branch_id: None | Unset | UUID = UNSET
    """ Id chi nhánh """
    contact_phone: None | str | Unset = UNSET
    """ Số điện thoại của khách """





    def to_dict(self) -> dict[str, Any]:
        from ..models.appointment_attendee_dto import AppointmentAttendeeDto # noqa: PLC0415
        from ..models.appointment_chain_item_dto import AppointmentChainItemDto # noqa: PLC0415
        from ..models.appointment_detail_dto_custom_fields_type_0 import AppointmentDetailDtoCustomFieldsType0 # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        title: None | str | Unset
        if isinstance(self.title, Unset):
            title = UNSET
        else:
            title = self.title

        appointment_type: None | str | Unset
        if isinstance(self.appointment_type, Unset):
            appointment_type = UNSET
        else:
            appointment_type = self.appointment_type

        contact_id: None | str | Unset
        if isinstance(self.contact_id, Unset):
            contact_id = UNSET
        elif isinstance(self.contact_id, UUID):
            contact_id = str(self.contact_id)
        else:
            contact_id = self.contact_id

        contact_name: None | str | Unset
        if isinstance(self.contact_name, Unset):
            contact_name = UNSET
        else:
            contact_name = self.contact_name

        start_time: str | Unset = UNSET
        if not isinstance(self.start_time, Unset):
            start_time = self.start_time.isoformat()

        end_time: str | Unset = UNSET
        if not isinstance(self.end_time, Unset):
            end_time = self.end_time.isoformat()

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

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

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

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        assignee_id: None | str | Unset
        if isinstance(self.assignee_id, Unset):
            assignee_id = UNSET
        elif isinstance(self.assignee_id, UUID):
            assignee_id = str(self.assignee_id)
        else:
            assignee_id = self.assignee_id

        assignee_name: None | str | Unset
        if isinstance(self.assignee_name, Unset):
            assignee_name = UNSET
        else:
            assignee_name = self.assignee_name

        source_id: None | str | Unset
        if isinstance(self.source_id, Unset):
            source_id = UNSET
        elif isinstance(self.source_id, UUID):
            source_id = str(self.source_id)
        else:
            source_id = self.source_id

        source_name: None | str | Unset
        if isinstance(self.source_name, Unset):
            source_name = UNSET
        else:
            source_name = self.source_name

        custom_fields: dict[str, Any] | None | Unset
        if isinstance(self.custom_fields, Unset):
            custom_fields = UNSET
        elif isinstance(self.custom_fields, AppointmentDetailDtoCustomFieldsType0):
            custom_fields = self.custom_fields.to_dict()
        else:
            custom_fields = self.custom_fields

        chain: list[dict[str, Any]] | None | Unset
        if isinstance(self.chain, Unset):
            chain = UNSET
        elif isinstance(self.chain, list):
            chain = []
            for chain_type_0_item_data in self.chain:
                chain_type_0_item = chain_type_0_item_data.to_dict()
                chain.append(chain_type_0_item)


        else:
            chain = self.chain

        outcome_summary: None | str | Unset
        if isinstance(self.outcome_summary, Unset):
            outcome_summary = UNSET
        else:
            outcome_summary = self.outcome_summary

        outcome_next_step: None | str | Unset
        if isinstance(self.outcome_next_step, Unset):
            outcome_next_step = UNSET
        else:
            outcome_next_step = self.outcome_next_step

        branch_id: None | str | Unset
        if isinstance(self.branch_id, Unset):
            branch_id = UNSET
        elif isinstance(self.branch_id, UUID):
            branch_id = str(self.branch_id)
        else:
            branch_id = self.branch_id

        contact_phone: None | str | Unset
        if isinstance(self.contact_phone, Unset):
            contact_phone = UNSET
        else:
            contact_phone = self.contact_phone


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if title is not UNSET:
            field_dict["title"] = title
        if appointment_type is not UNSET:
            field_dict["appointmentType"] = appointment_type
        if contact_id is not UNSET:
            field_dict["contactId"] = contact_id
        if contact_name is not UNSET:
            field_dict["contactName"] = contact_name
        if start_time is not UNSET:
            field_dict["startTime"] = start_time
        if end_time is not UNSET:
            field_dict["endTime"] = end_time
        if location is not UNSET:
            field_dict["location"] = location
        if location_type is not UNSET:
            field_dict["locationType"] = location_type
        if reminder_minutes is not UNSET:
            field_dict["reminderMinutes"] = reminder_minutes
        if status is not UNSET:
            field_dict["status"] = status
        if attendees is not UNSET:
            field_dict["attendees"] = attendees
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if assignee_id is not UNSET:
            field_dict["assigneeId"] = assignee_id
        if assignee_name is not UNSET:
            field_dict["assigneeName"] = assignee_name
        if source_id is not UNSET:
            field_dict["sourceId"] = source_id
        if source_name is not UNSET:
            field_dict["sourceName"] = source_name
        if custom_fields is not UNSET:
            field_dict["customFields"] = custom_fields
        if chain is not UNSET:
            field_dict["chain"] = chain
        if outcome_summary is not UNSET:
            field_dict["outcomeSummary"] = outcome_summary
        if outcome_next_step is not UNSET:
            field_dict["outcomeNextStep"] = outcome_next_step
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if contact_phone is not UNSET:
            field_dict["contactPhone"] = contact_phone

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.appointment_attendee_dto import AppointmentAttendeeDto # noqa: PLC0415
        from ..models.appointment_chain_item_dto import AppointmentChainItemDto # noqa: PLC0415
        from ..models.appointment_detail_dto_custom_fields_type_0 import AppointmentDetailDtoCustomFieldsType0 # noqa: PLC0415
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


        def _parse_appointment_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        appointment_type = _parse_appointment_type(d.pop("appointmentType", UNSET))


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


        def _parse_contact_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_name = _parse_contact_name(d.pop("contactName", UNSET))


        _start_time = d.pop("startTime", UNSET)
        start_time: datetime.datetime | Unset
        if isinstance(_start_time,  Unset):
            start_time = UNSET
        else:
            start_time = datetime.datetime.fromisoformat(_start_time)




        _end_time = d.pop("endTime", UNSET)
        end_time: datetime.datetime | Unset
        if isinstance(_end_time,  Unset):
            end_time = UNSET
        else:
            end_time = datetime.datetime.fromisoformat(_end_time)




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

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_attendees(data: object) -> list[AppointmentAttendeeDto] | None | Unset:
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
                    attendees_type_0_item = AppointmentAttendeeDto.from_dict(attendees_type_0_item_data)



                    attendees_type_0.append(attendees_type_0_item)

                return attendees_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AppointmentAttendeeDto] | None | Unset, data)

        attendees = _parse_attendees(d.pop("attendees", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        _updated_at = d.pop("updatedAt", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at,  Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)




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


        def _parse_assignee_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        assignee_name = _parse_assignee_name(d.pop("assigneeName", UNSET))


        def _parse_source_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                source_id_type_0 = UUID(data)



                return source_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        source_id = _parse_source_id(d.pop("sourceId", UNSET))


        def _parse_source_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source_name = _parse_source_name(d.pop("sourceName", UNSET))


        def _parse_custom_fields(data: object) -> AppointmentDetailDtoCustomFieldsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                custom_fields_type_0 = AppointmentDetailDtoCustomFieldsType0.from_dict(data)



                return custom_fields_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AppointmentDetailDtoCustomFieldsType0 | None | Unset, data)

        custom_fields = _parse_custom_fields(d.pop("customFields", UNSET))


        def _parse_chain(data: object) -> list[AppointmentChainItemDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                chain_type_0 = []
                _chain_type_0 = data
                for chain_type_0_item_data in (_chain_type_0):
                    chain_type_0_item = AppointmentChainItemDto.from_dict(chain_type_0_item_data)



                    chain_type_0.append(chain_type_0_item)

                return chain_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AppointmentChainItemDto] | None | Unset, data)

        chain = _parse_chain(d.pop("chain", UNSET))


        def _parse_outcome_summary(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        outcome_summary = _parse_outcome_summary(d.pop("outcomeSummary", UNSET))


        def _parse_outcome_next_step(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        outcome_next_step = _parse_outcome_next_step(d.pop("outcomeNextStep", UNSET))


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


        def _parse_contact_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_phone = _parse_contact_phone(d.pop("contactPhone", UNSET))


        appointment_detail_dto = cls(
            id=id,
            title=title,
            appointment_type=appointment_type,
            contact_id=contact_id,
            contact_name=contact_name,
            start_time=start_time,
            end_time=end_time,
            location=location,
            location_type=location_type,
            reminder_minutes=reminder_minutes,
            status=status,
            attendees=attendees,
            created_at=created_at,
            updated_at=updated_at,
            assignee_id=assignee_id,
            assignee_name=assignee_name,
            source_id=source_id,
            source_name=source_name,
            custom_fields=custom_fields,
            chain=chain,
            outcome_summary=outcome_summary,
            outcome_next_step=outcome_next_step,
            branch_id=branch_id,
            contact_phone=contact_phone,
        )

        return appointment_detail_dto

