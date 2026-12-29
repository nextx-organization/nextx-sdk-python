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
  from ..models.directive_item_dto import DirectiveItemDto





T = TypeVar("T", bound="DirectivePartDto")



@_attrs_define
class DirectivePartDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    unit_type: None | str | Unset = UNSET
    """ Loại đơn vị """
    unit_id: UUID | Unset = UNSET
    """ Id đơn vị """
    unit_name: None | str | Unset = UNSET
    """ Tên đơn vị tính """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    receiver_user_id: None | Unset | UUID = UNSET
    """ Id người nhận """
    receiver_name: None | str | Unset = UNSET
    """ Tên người nhận """
    receiver_is_override: bool | Unset = UNSET
    """ Người nhận được chỉ định riêng """
    sent_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm gửi """
    accepted_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm chấp nhận """
    accepted_by: None | Unset | UUID = UNSET
    """ Id người nhận """
    returned_at: datetime.datetime | None | Unset = UNSET
    """ Trả lại lúc """
    return_reason: None | str | Unset = UNSET
    """ Lý do trả lại """
    revision_note: None | str | Unset = UNSET
    """ Nội dung cần sửa """
    revision_requested_at: datetime.datetime | None | Unset = UNSET
    """ Yêu cầu sửa lúc """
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
    suggested_task_list_id: None | Unset | UUID = UNSET
    """ Id danh sách việc gợi ý """
    items: list[DirectiveItemDto] | None | Unset = UNSET
    """ Danh sách các dòng """





    def to_dict(self) -> dict[str, Any]:
        from ..models.directive_item_dto import DirectiveItemDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        unit_type: None | str | Unset
        if isinstance(self.unit_type, Unset):
            unit_type = UNSET
        else:
            unit_type = self.unit_type

        unit_id: str | Unset = UNSET
        if not isinstance(self.unit_id, Unset):
            unit_id = str(self.unit_id)

        unit_name: None | str | Unset
        if isinstance(self.unit_name, Unset):
            unit_name = UNSET
        else:
            unit_name = self.unit_name

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        receiver_user_id: None | str | Unset
        if isinstance(self.receiver_user_id, Unset):
            receiver_user_id = UNSET
        elif isinstance(self.receiver_user_id, UUID):
            receiver_user_id = str(self.receiver_user_id)
        else:
            receiver_user_id = self.receiver_user_id

        receiver_name: None | str | Unset
        if isinstance(self.receiver_name, Unset):
            receiver_name = UNSET
        else:
            receiver_name = self.receiver_name

        receiver_is_override = self.receiver_is_override

        sent_at: None | str | Unset
        if isinstance(self.sent_at, Unset):
            sent_at = UNSET
        elif isinstance(self.sent_at, datetime.datetime):
            sent_at = self.sent_at.isoformat()
        else:
            sent_at = self.sent_at

        accepted_at: None | str | Unset
        if isinstance(self.accepted_at, Unset):
            accepted_at = UNSET
        elif isinstance(self.accepted_at, datetime.datetime):
            accepted_at = self.accepted_at.isoformat()
        else:
            accepted_at = self.accepted_at

        accepted_by: None | str | Unset
        if isinstance(self.accepted_by, Unset):
            accepted_by = UNSET
        elif isinstance(self.accepted_by, UUID):
            accepted_by = str(self.accepted_by)
        else:
            accepted_by = self.accepted_by

        returned_at: None | str | Unset
        if isinstance(self.returned_at, Unset):
            returned_at = UNSET
        elif isinstance(self.returned_at, datetime.datetime):
            returned_at = self.returned_at.isoformat()
        else:
            returned_at = self.returned_at

        return_reason: None | str | Unset
        if isinstance(self.return_reason, Unset):
            return_reason = UNSET
        else:
            return_reason = self.return_reason

        revision_note: None | str | Unset
        if isinstance(self.revision_note, Unset):
            revision_note = UNSET
        else:
            revision_note = self.revision_note

        revision_requested_at: None | str | Unset
        if isinstance(self.revision_requested_at, Unset):
            revision_requested_at = UNSET
        elif isinstance(self.revision_requested_at, datetime.datetime):
            revision_requested_at = self.revision_requested_at.isoformat()
        else:
            revision_requested_at = self.revision_requested_at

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

        suggested_task_list_id: None | str | Unset
        if isinstance(self.suggested_task_list_id, Unset):
            suggested_task_list_id = UNSET
        elif isinstance(self.suggested_task_list_id, UUID):
            suggested_task_list_id = str(self.suggested_task_list_id)
        else:
            suggested_task_list_id = self.suggested_task_list_id

        items: list[dict[str, Any]] | None | Unset
        if isinstance(self.items, Unset):
            items = UNSET
        elif isinstance(self.items, list):
            items = []
            for items_type_0_item_data in self.items:
                items_type_0_item = items_type_0_item_data.to_dict()
                items.append(items_type_0_item)


        else:
            items = self.items


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if unit_type is not UNSET:
            field_dict["unitType"] = unit_type
        if unit_id is not UNSET:
            field_dict["unitId"] = unit_id
        if unit_name is not UNSET:
            field_dict["unitName"] = unit_name
        if status is not UNSET:
            field_dict["status"] = status
        if receiver_user_id is not UNSET:
            field_dict["receiverUserId"] = receiver_user_id
        if receiver_name is not UNSET:
            field_dict["receiverName"] = receiver_name
        if receiver_is_override is not UNSET:
            field_dict["receiverIsOverride"] = receiver_is_override
        if sent_at is not UNSET:
            field_dict["sentAt"] = sent_at
        if accepted_at is not UNSET:
            field_dict["acceptedAt"] = accepted_at
        if accepted_by is not UNSET:
            field_dict["acceptedBy"] = accepted_by
        if returned_at is not UNSET:
            field_dict["returnedAt"] = returned_at
        if return_reason is not UNSET:
            field_dict["returnReason"] = return_reason
        if revision_note is not UNSET:
            field_dict["revisionNote"] = revision_note
        if revision_requested_at is not UNSET:
            field_dict["revisionRequestedAt"] = revision_requested_at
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
        if suggested_task_list_id is not UNSET:
            field_dict["suggestedTaskListId"] = suggested_task_list_id
        if items is not UNSET:
            field_dict["items"] = items

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.directive_item_dto import DirectiveItemDto # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_unit_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit_type = _parse_unit_type(d.pop("unitType", UNSET))


        _unit_id = d.pop("unitId", UNSET)
        unit_id: UUID | Unset
        if isinstance(_unit_id,  Unset):
            unit_id = UNSET
        else:
            unit_id = UUID(_unit_id)




        def _parse_unit_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit_name = _parse_unit_name(d.pop("unitName", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_receiver_user_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                receiver_user_id_type_0 = UUID(data)



                return receiver_user_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        receiver_user_id = _parse_receiver_user_id(d.pop("receiverUserId", UNSET))


        def _parse_receiver_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        receiver_name = _parse_receiver_name(d.pop("receiverName", UNSET))


        receiver_is_override = d.pop("receiverIsOverride", UNSET)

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


        def _parse_accepted_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                accepted_at_type_0 = datetime.datetime.fromisoformat(data)



                return accepted_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        accepted_at = _parse_accepted_at(d.pop("acceptedAt", UNSET))


        def _parse_accepted_by(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                accepted_by_type_0 = UUID(data)



                return accepted_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        accepted_by = _parse_accepted_by(d.pop("acceptedBy", UNSET))


        def _parse_returned_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                returned_at_type_0 = datetime.datetime.fromisoformat(data)



                return returned_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        returned_at = _parse_returned_at(d.pop("returnedAt", UNSET))


        def _parse_return_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        return_reason = _parse_return_reason(d.pop("returnReason", UNSET))


        def _parse_revision_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        revision_note = _parse_revision_note(d.pop("revisionNote", UNSET))


        def _parse_revision_requested_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                revision_requested_at_type_0 = datetime.datetime.fromisoformat(data)



                return revision_requested_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        revision_requested_at = _parse_revision_requested_at(d.pop("revisionRequestedAt", UNSET))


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

        def _parse_suggested_task_list_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                suggested_task_list_id_type_0 = UUID(data)



                return suggested_task_list_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        suggested_task_list_id = _parse_suggested_task_list_id(d.pop("suggestedTaskListId", UNSET))


        def _parse_items(data: object) -> list[DirectiveItemDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                items_type_0 = []
                _items_type_0 = data
                for items_type_0_item_data in (_items_type_0):
                    items_type_0_item = DirectiveItemDto.from_dict(items_type_0_item_data)



                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DirectiveItemDto] | None | Unset, data)

        items = _parse_items(d.pop("items", UNSET))


        directive_part_dto = cls(
            id=id,
            unit_type=unit_type,
            unit_id=unit_id,
            unit_name=unit_name,
            status=status,
            receiver_user_id=receiver_user_id,
            receiver_name=receiver_name,
            receiver_is_override=receiver_is_override,
            sent_at=sent_at,
            accepted_at=accepted_at,
            accepted_by=accepted_by,
            returned_at=returned_at,
            return_reason=return_reason,
            revision_note=revision_note,
            revision_requested_at=revision_requested_at,
            unaccepted_hours=unaccepted_hours,
            item_count=item_count,
            accepted_count=accepted_count,
            dropped_count=dropped_count,
            done_tasks=done_tasks,
            accepted_tasks=accepted_tasks,
            suggested_task_list_id=suggested_task_list_id,
            items=items,
        )

        return directive_part_dto

