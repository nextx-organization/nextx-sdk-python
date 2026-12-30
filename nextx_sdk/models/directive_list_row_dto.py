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






T = TypeVar("T", bound="DirectiveListRowDto")



@_attrs_define
class DirectiveListRowDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    title: None | str | Unset = UNSET
    """ Tiêu đề """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    due_at: datetime.datetime | None | Unset = UNSET
    """ Hạn hoàn thành """
    sent_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm gửi """
    created_by: UUID | Unset = UNSET
    """ Id người tạo """
    part_id: None | Unset | UUID = UNSET
    """ Id phần """
    part_status: None | str | Unset = UNSET
    """ Trạng thái phần """
    unit_name: None | str | Unset = UNSET
    """ Tên đơn vị tính """
    unaccepted_hours: int | None | Unset = UNSET
    """ Số giờ chưa ai nhận """
    item_count: int | Unset = UNSET
    """ Số dòng hàng """
    accepted_count: int | Unset = UNSET
    """ Số đã nhận """
    dropped_count: int | Unset = UNSET
    """ Số đã bỏ """
    done_tasks: int | Unset = UNSET
    """ Số việc đã xong """
    accepted_tasks: int | Unset = UNSET
    """ Số việc đã nhận """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        title: None | str | Unset
        if isinstance(self.title, Unset):
            title = UNSET
        else:
            title = self.title

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        due_at: None | str | Unset
        if isinstance(self.due_at, Unset):
            due_at = UNSET
        elif isinstance(self.due_at, datetime.datetime):
            due_at = self.due_at.isoformat()
        else:
            due_at = self.due_at

        sent_at: None | str | Unset
        if isinstance(self.sent_at, Unset):
            sent_at = UNSET
        elif isinstance(self.sent_at, datetime.datetime):
            sent_at = self.sent_at.isoformat()
        else:
            sent_at = self.sent_at

        created_by: str | Unset = UNSET
        if not isinstance(self.created_by, Unset):
            created_by = str(self.created_by)

        part_id: None | str | Unset
        if isinstance(self.part_id, Unset):
            part_id = UNSET
        elif isinstance(self.part_id, UUID):
            part_id = str(self.part_id)
        else:
            part_id = self.part_id

        part_status: None | str | Unset
        if isinstance(self.part_status, Unset):
            part_status = UNSET
        else:
            part_status = self.part_status

        unit_name: None | str | Unset
        if isinstance(self.unit_name, Unset):
            unit_name = UNSET
        else:
            unit_name = self.unit_name

        unaccepted_hours: int | None | Unset
        if isinstance(self.unaccepted_hours, Unset):
            unaccepted_hours = UNSET
        else:
            unaccepted_hours = self.unaccepted_hours

        item_count = self.item_count

        accepted_count = self.accepted_count

        dropped_count = self.dropped_count

        done_tasks = self.done_tasks

        accepted_tasks = self.accepted_tasks


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if title is not UNSET:
            field_dict["title"] = title
        if status is not UNSET:
            field_dict["status"] = status
        if due_at is not UNSET:
            field_dict["dueAt"] = due_at
        if sent_at is not UNSET:
            field_dict["sentAt"] = sent_at
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if part_id is not UNSET:
            field_dict["partId"] = part_id
        if part_status is not UNSET:
            field_dict["partStatus"] = part_status
        if unit_name is not UNSET:
            field_dict["unitName"] = unit_name
        if unaccepted_hours is not UNSET:
            field_dict["unacceptedHours"] = unaccepted_hours
        if item_count is not UNSET:
            field_dict["itemCount"] = item_count
        if accepted_count is not UNSET:
            field_dict["acceptedCount"] = accepted_count
        if dropped_count is not UNSET:
            field_dict["droppedCount"] = dropped_count
        if done_tasks is not UNSET:
            field_dict["doneTasks"] = done_tasks
        if accepted_tasks is not UNSET:
            field_dict["acceptedTasks"] = accepted_tasks

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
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


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_due_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                due_at_type_0 = datetime.datetime.fromisoformat(data)



                return due_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        due_at = _parse_due_at(d.pop("dueAt", UNSET))


        def _parse_sent_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sent_at_type_0 = datetime.datetime.fromisoformat(data)



                return sent_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        sent_at = _parse_sent_at(d.pop("sentAt", UNSET))


        _created_by = d.pop("createdBy", UNSET)
        created_by: UUID | Unset
        if isinstance(_created_by,  Unset):
            created_by = UNSET
        else:
            created_by = UUID(_created_by)




        def _parse_part_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                part_id_type_0 = UUID(data)



                return part_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        part_id = _parse_part_id(d.pop("partId", UNSET))


        def _parse_part_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        part_status = _parse_part_status(d.pop("partStatus", UNSET))


        def _parse_unit_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit_name = _parse_unit_name(d.pop("unitName", UNSET))


        def _parse_unaccepted_hours(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        unaccepted_hours = _parse_unaccepted_hours(d.pop("unacceptedHours", UNSET))


        item_count = d.pop("itemCount", UNSET)

        accepted_count = d.pop("acceptedCount", UNSET)

        dropped_count = d.pop("droppedCount", UNSET)

        done_tasks = d.pop("doneTasks", UNSET)

        accepted_tasks = d.pop("acceptedTasks", UNSET)

        directive_list_row_dto = cls(
            id=id,
            title=title,
            status=status,
            due_at=due_at,
            sent_at=sent_at,
            created_by=created_by,
            part_id=part_id,
            part_status=part_status,
            unit_name=unit_name,
            unaccepted_hours=unaccepted_hours,
            item_count=item_count,
            accepted_count=accepted_count,
            dropped_count=dropped_count,
            done_tasks=done_tasks,
            accepted_tasks=accepted_tasks,
        )

        return directive_list_row_dto

