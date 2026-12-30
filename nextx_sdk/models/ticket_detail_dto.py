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
  from ..models.ticket_detail_dto_custom_fields_type_0 import TicketDetailDtoCustomFieldsType0





T = TypeVar("T", bound="TicketDetailDto")



@_attrs_define
class TicketDetailDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    subject: None | str | Unset = UNSET
    """ Tiêu đề """
    description: None | str | Unset = UNSET
    """ Mô tả """
    contact_id: UUID | Unset = UNSET
    """ Id khách hàng trong CRM """
    contact_name: None | str | Unset = UNSET
    """ Tên khách """
    category: None | str | Unset = UNSET
    """ Nhóm phân loại """
    priority: None | str | Unset = UNSET
    """ Mức ưu tiên """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    assignee_id: None | Unset | UUID = UNSET
    """ Id người được giao """
    assignee_name: None | str | Unset = UNSET
    """ Người phụ trách """
    source: None | str | Unset = UNSET
    """ Nguồn """
    first_response_at: datetime.datetime | None | Unset = UNSET
    """ Phản hồi đầu tiên lúc """
    resolved_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm đóng """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    updated_at: datetime.datetime | Unset = UNSET
    """ Thời điểm cập nhật gần nhất """
    due_date: datetime.datetime | None | Unset = UNSET
    """ Ngày đến hạn """
    sla_status: None | str | Unset = UNSET
    """ Tình trạng hạn xử lý """
    sla_breached_at: datetime.datetime | None | Unset = UNSET
    """ Quá hạn lúc """
    resolution_note: None | str | Unset = UNSET
    """ Ghi chú xử lý """
    resolved_by: None | Unset | UUID = UNSET
    """ Id người xử lý """
    resolved_by_name: None | str | Unset = UNSET
    """ Người xử lý """
    reopen_count: int | Unset = UNSET
    """ Số lần mở lại """
    custom_fields: None | TicketDetailDtoCustomFieldsType0 | Unset = UNSET
    """ Giá trị các trường tuỳ chỉnh, dạng mã trường và giá trị """





    def to_dict(self) -> dict[str, Any]:
        from ..models.ticket_detail_dto_custom_fields_type_0 import TicketDetailDtoCustomFieldsType0 # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        subject: None | str | Unset
        if isinstance(self.subject, Unset):
            subject = UNSET
        else:
            subject = self.subject

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        contact_id: str | Unset = UNSET
        if not isinstance(self.contact_id, Unset):
            contact_id = str(self.contact_id)

        contact_name: None | str | Unset
        if isinstance(self.contact_name, Unset):
            contact_name = UNSET
        else:
            contact_name = self.contact_name

        category: None | str | Unset
        if isinstance(self.category, Unset):
            category = UNSET
        else:
            category = self.category

        priority: None | str | Unset
        if isinstance(self.priority, Unset):
            priority = UNSET
        else:
            priority = self.priority

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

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

        source: None | str | Unset
        if isinstance(self.source, Unset):
            source = UNSET
        else:
            source = self.source

        first_response_at: None | str | Unset
        if isinstance(self.first_response_at, Unset):
            first_response_at = UNSET
        elif isinstance(self.first_response_at, datetime.datetime):
            first_response_at = self.first_response_at.isoformat()
        else:
            first_response_at = self.first_response_at

        resolved_at: None | str | Unset
        if isinstance(self.resolved_at, Unset):
            resolved_at = UNSET
        elif isinstance(self.resolved_at, datetime.datetime):
            resolved_at = self.resolved_at.isoformat()
        else:
            resolved_at = self.resolved_at

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        due_date: None | str | Unset
        if isinstance(self.due_date, Unset):
            due_date = UNSET
        elif isinstance(self.due_date, datetime.datetime):
            due_date = self.due_date.isoformat()
        else:
            due_date = self.due_date

        sla_status: None | str | Unset
        if isinstance(self.sla_status, Unset):
            sla_status = UNSET
        else:
            sla_status = self.sla_status

        sla_breached_at: None | str | Unset
        if isinstance(self.sla_breached_at, Unset):
            sla_breached_at = UNSET
        elif isinstance(self.sla_breached_at, datetime.datetime):
            sla_breached_at = self.sla_breached_at.isoformat()
        else:
            sla_breached_at = self.sla_breached_at

        resolution_note: None | str | Unset
        if isinstance(self.resolution_note, Unset):
            resolution_note = UNSET
        else:
            resolution_note = self.resolution_note

        resolved_by: None | str | Unset
        if isinstance(self.resolved_by, Unset):
            resolved_by = UNSET
        elif isinstance(self.resolved_by, UUID):
            resolved_by = str(self.resolved_by)
        else:
            resolved_by = self.resolved_by

        resolved_by_name: None | str | Unset
        if isinstance(self.resolved_by_name, Unset):
            resolved_by_name = UNSET
        else:
            resolved_by_name = self.resolved_by_name

        reopen_count = self.reopen_count

        custom_fields: dict[str, Any] | None | Unset
        if isinstance(self.custom_fields, Unset):
            custom_fields = UNSET
        elif isinstance(self.custom_fields, TicketDetailDtoCustomFieldsType0):
            custom_fields = self.custom_fields.to_dict()
        else:
            custom_fields = self.custom_fields


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if subject is not UNSET:
            field_dict["subject"] = subject
        if description is not UNSET:
            field_dict["description"] = description
        if contact_id is not UNSET:
            field_dict["contactId"] = contact_id
        if contact_name is not UNSET:
            field_dict["contactName"] = contact_name
        if category is not UNSET:
            field_dict["category"] = category
        if priority is not UNSET:
            field_dict["priority"] = priority
        if status is not UNSET:
            field_dict["status"] = status
        if assignee_id is not UNSET:
            field_dict["assigneeId"] = assignee_id
        if assignee_name is not UNSET:
            field_dict["assigneeName"] = assignee_name
        if source is not UNSET:
            field_dict["source"] = source
        if first_response_at is not UNSET:
            field_dict["firstResponseAt"] = first_response_at
        if resolved_at is not UNSET:
            field_dict["resolvedAt"] = resolved_at
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if due_date is not UNSET:
            field_dict["dueDate"] = due_date
        if sla_status is not UNSET:
            field_dict["slaStatus"] = sla_status
        if sla_breached_at is not UNSET:
            field_dict["slaBreachedAt"] = sla_breached_at
        if resolution_note is not UNSET:
            field_dict["resolutionNote"] = resolution_note
        if resolved_by is not UNSET:
            field_dict["resolvedBy"] = resolved_by
        if resolved_by_name is not UNSET:
            field_dict["resolvedByName"] = resolved_by_name
        if reopen_count is not UNSET:
            field_dict["reopenCount"] = reopen_count
        if custom_fields is not UNSET:
            field_dict["customFields"] = custom_fields

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ticket_detail_dto_custom_fields_type_0 import TicketDetailDtoCustomFieldsType0 # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_subject(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        subject = _parse_subject(d.pop("subject", UNSET))


        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        _contact_id = d.pop("contactId", UNSET)
        contact_id: UUID | Unset
        if isinstance(_contact_id,  Unset):
            contact_id = UNSET
        else:
            contact_id = UUID(_contact_id)




        def _parse_contact_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_name = _parse_contact_name(d.pop("contactName", UNSET))


        def _parse_category(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        category = _parse_category(d.pop("category", UNSET))


        def _parse_priority(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        priority = _parse_priority(d.pop("priority", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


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


        def _parse_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source = _parse_source(d.pop("source", UNSET))


        def _parse_first_response_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                first_response_at_type_0 = datetime.datetime.fromisoformat(data)



                return first_response_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        first_response_at = _parse_first_response_at(d.pop("firstResponseAt", UNSET))


        def _parse_resolved_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                resolved_at_type_0 = datetime.datetime.fromisoformat(data)



                return resolved_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        resolved_at = _parse_resolved_at(d.pop("resolvedAt", UNSET))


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




        def _parse_due_date(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                due_date_type_0 = datetime.datetime.fromisoformat(data)



                return due_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        due_date = _parse_due_date(d.pop("dueDate", UNSET))


        def _parse_sla_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sla_status = _parse_sla_status(d.pop("slaStatus", UNSET))


        def _parse_sla_breached_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sla_breached_at_type_0 = datetime.datetime.fromisoformat(data)



                return sla_breached_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        sla_breached_at = _parse_sla_breached_at(d.pop("slaBreachedAt", UNSET))


        def _parse_resolution_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        resolution_note = _parse_resolution_note(d.pop("resolutionNote", UNSET))


        def _parse_resolved_by(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                resolved_by_type_0 = UUID(data)



                return resolved_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        resolved_by = _parse_resolved_by(d.pop("resolvedBy", UNSET))


        def _parse_resolved_by_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        resolved_by_name = _parse_resolved_by_name(d.pop("resolvedByName", UNSET))


        reopen_count = d.pop("reopenCount", UNSET)

        def _parse_custom_fields(data: object) -> None | TicketDetailDtoCustomFieldsType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                custom_fields_type_0 = TicketDetailDtoCustomFieldsType0.from_dict(data)



                return custom_fields_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TicketDetailDtoCustomFieldsType0 | Unset, data)

        custom_fields = _parse_custom_fields(d.pop("customFields", UNSET))


        ticket_detail_dto = cls(
            id=id,
            subject=subject,
            description=description,
            contact_id=contact_id,
            contact_name=contact_name,
            category=category,
            priority=priority,
            status=status,
            assignee_id=assignee_id,
            assignee_name=assignee_name,
            source=source,
            first_response_at=first_response_at,
            resolved_at=resolved_at,
            created_at=created_at,
            updated_at=updated_at,
            due_date=due_date,
            sla_status=sla_status,
            sla_breached_at=sla_breached_at,
            resolution_note=resolution_note,
            resolved_by=resolved_by,
            resolved_by_name=resolved_by_name,
            reopen_count=reopen_count,
            custom_fields=custom_fields,
        )

        return ticket_detail_dto

