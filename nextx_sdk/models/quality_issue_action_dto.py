from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.quality_issue_action_dto_kind import check_quality_issue_action_dto_kind
from ..models.quality_issue_action_dto_kind import QualityIssueActionDtoKind
from ..models.quality_issue_action_dto_status import check_quality_issue_action_dto_status
from ..models.quality_issue_action_dto_status import QualityIssueActionDtoStatus
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="QualityIssueActionDto")



@_attrs_define
class QualityIssueActionDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    name: None | str | Unset = UNSET
    """ Tên """
    kind: QualityIssueActionDtoKind | Unset = UNSET
    """ Loại hành động """
    assignee_id: None | Unset | UUID = UNSET
    """ Id người được giao """
    due_on: datetime.date | None | Unset = UNSET
    """ Hạn hoàn thành """
    status: QualityIssueActionDtoStatus | Unset = UNSET
    """ Trạng thái """
    is_overdue: bool | Unset = UNSET
    """ Đã quá hạn """
    has_open_task: bool | Unset = UNSET
    """ `true` khi còn công việc chưa xong """
    done_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm hoàn thành """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind


        assignee_id: None | str | Unset
        if isinstance(self.assignee_id, Unset):
            assignee_id = UNSET
        elif isinstance(self.assignee_id, UUID):
            assignee_id = str(self.assignee_id)
        else:
            assignee_id = self.assignee_id

        due_on: None | str | Unset
        if isinstance(self.due_on, Unset):
            due_on = UNSET
        elif isinstance(self.due_on, datetime.date):
            due_on = self.due_on.isoformat()
        else:
            due_on = self.due_on

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        is_overdue = self.is_overdue

        has_open_task = self.has_open_task

        done_at: None | str | Unset
        if isinstance(self.done_at, Unset):
            done_at = UNSET
        elif isinstance(self.done_at, datetime.datetime):
            done_at = self.done_at.isoformat()
        else:
            done_at = self.done_at


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if kind is not UNSET:
            field_dict["kind"] = kind
        if assignee_id is not UNSET:
            field_dict["assigneeId"] = assignee_id
        if due_on is not UNSET:
            field_dict["dueOn"] = due_on
        if status is not UNSET:
            field_dict["status"] = status
        if is_overdue is not UNSET:
            field_dict["isOverdue"] = is_overdue
        if has_open_task is not UNSET:
            field_dict["hasOpenTask"] = has_open_task
        if done_at is not UNSET:
            field_dict["doneAt"] = done_at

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




        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        _kind = d.pop("kind", UNSET)
        kind: QualityIssueActionDtoKind | Unset
        if isinstance(_kind,  Unset):
            kind = UNSET
        else:
            kind = check_quality_issue_action_dto_kind(_kind)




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


        def _parse_due_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                due_on_type_0 = datetime.date.fromisoformat(data)



                return due_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        due_on = _parse_due_on(d.pop("dueOn", UNSET))


        _status = d.pop("status", UNSET)
        status: QualityIssueActionDtoStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_quality_issue_action_dto_status(_status)




        is_overdue = d.pop("isOverdue", UNSET)

        has_open_task = d.pop("hasOpenTask", UNSET)

        def _parse_done_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                done_at_type_0 = datetime.datetime.fromisoformat(data)



                return done_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        done_at = _parse_done_at(d.pop("doneAt", UNSET))


        quality_issue_action_dto = cls(
            id=id,
            name=name,
            kind=kind,
            assignee_id=assignee_id,
            due_on=due_on,
            status=status,
            is_overdue=is_overdue,
            has_open_task=has_open_task,
            done_at=done_at,
        )

        return quality_issue_action_dto

