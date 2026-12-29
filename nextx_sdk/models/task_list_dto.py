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






T = TypeVar("T", bound="TaskListDto")



@_attrs_define
class TaskListDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    name: None | str | Unset = UNSET
    """ Tên """
    color_tag: None | str | Unset = UNSET
    """ Màu nhãn """
    owner_id: UUID | Unset = UNSET
    """ Id người phụ trách """
    is_archived: bool | Unset = UNSET
    """ Đã lưu trữ """
    sort_order: int | Unset = UNSET
    """ Thứ tự hiển thị """
    task_count: int | Unset = UNSET
    """ Số việc """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    group_id: None | Unset | UUID = UNSET
    """ Id nhóm """
    is_pinned: bool | Unset = UNSET
    """ Đã ghim """
    pin_sort_order: int | None | Unset = UNSET
    overdue_count: int | Unset = UNSET
    """ Số quá hạn """
    health: None | str | Unset = UNSET
    """ Tình trạng dự án """
    lead_user_id: None | Unset | UUID = UNSET
    """ Id người dẫn dắt """
    due_at: datetime.datetime | None | Unset = UNSET
    """ Hạn hoàn thành """
    is_template: bool | Unset = UNSET
    """ Là mẫu """
    unassigned_count: int | Unset = UNSET
    """ Số chưa giao """
    open_count: int | Unset = UNSET
    """ Số đang mở """
    done_count: int | Unset = UNSET
    """ Số đã xong """
    last_activity_at: datetime.datetime | None | Unset = UNSET
    """ Hoạt động gần nhất lúc """
    is_project: bool | Unset = UNSET
    """ Là dự án """
    project_status: None | str | Unset = UNSET
    """ Trạng thái dự án """
    requires_review: bool | Unset = UNSET
    """ Xong việc phải có người duyệt """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        color_tag: None | str | Unset
        if isinstance(self.color_tag, Unset):
            color_tag = UNSET
        else:
            color_tag = self.color_tag

        owner_id: str | Unset = UNSET
        if not isinstance(self.owner_id, Unset):
            owner_id = str(self.owner_id)

        is_archived = self.is_archived

        sort_order = self.sort_order

        task_count = self.task_count

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        group_id: None | str | Unset
        if isinstance(self.group_id, Unset):
            group_id = UNSET
        elif isinstance(self.group_id, UUID):
            group_id = str(self.group_id)
        else:
            group_id = self.group_id

        is_pinned = self.is_pinned

        pin_sort_order: int | None | Unset
        if isinstance(self.pin_sort_order, Unset):
            pin_sort_order = UNSET
        else:
            pin_sort_order = self.pin_sort_order

        overdue_count = self.overdue_count

        health: None | str | Unset
        if isinstance(self.health, Unset):
            health = UNSET
        else:
            health = self.health

        lead_user_id: None | str | Unset
        if isinstance(self.lead_user_id, Unset):
            lead_user_id = UNSET
        elif isinstance(self.lead_user_id, UUID):
            lead_user_id = str(self.lead_user_id)
        else:
            lead_user_id = self.lead_user_id

        due_at: None | str | Unset
        if isinstance(self.due_at, Unset):
            due_at = UNSET
        elif isinstance(self.due_at, datetime.datetime):
            due_at = self.due_at.isoformat()
        else:
            due_at = self.due_at

        is_template = self.is_template

        unassigned_count = self.unassigned_count

        open_count = self.open_count

        done_count = self.done_count

        last_activity_at: None | str | Unset
        if isinstance(self.last_activity_at, Unset):
            last_activity_at = UNSET
        elif isinstance(self.last_activity_at, datetime.datetime):
            last_activity_at = self.last_activity_at.isoformat()
        else:
            last_activity_at = self.last_activity_at

        is_project = self.is_project

        project_status: None | str | Unset
        if isinstance(self.project_status, Unset):
            project_status = UNSET
        else:
            project_status = self.project_status

        requires_review = self.requires_review


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if color_tag is not UNSET:
            field_dict["colorTag"] = color_tag
        if owner_id is not UNSET:
            field_dict["ownerId"] = owner_id
        if is_archived is not UNSET:
            field_dict["isArchived"] = is_archived
        if sort_order is not UNSET:
            field_dict["sortOrder"] = sort_order
        if task_count is not UNSET:
            field_dict["taskCount"] = task_count
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if group_id is not UNSET:
            field_dict["groupId"] = group_id
        if is_pinned is not UNSET:
            field_dict["isPinned"] = is_pinned
        if pin_sort_order is not UNSET:
            field_dict["pinSortOrder"] = pin_sort_order
        if overdue_count is not UNSET:
            field_dict["overdueCount"] = overdue_count
        if health is not UNSET:
            field_dict["health"] = health
        if lead_user_id is not UNSET:
            field_dict["leadUserId"] = lead_user_id
        if due_at is not UNSET:
            field_dict["dueAt"] = due_at
        if is_template is not UNSET:
            field_dict["isTemplate"] = is_template
        if unassigned_count is not UNSET:
            field_dict["unassignedCount"] = unassigned_count
        if open_count is not UNSET:
            field_dict["openCount"] = open_count
        if done_count is not UNSET:
            field_dict["doneCount"] = done_count
        if last_activity_at is not UNSET:
            field_dict["lastActivityAt"] = last_activity_at
        if is_project is not UNSET:
            field_dict["isProject"] = is_project
        if project_status is not UNSET:
            field_dict["projectStatus"] = project_status
        if requires_review is not UNSET:
            field_dict["requiresReview"] = requires_review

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


        def _parse_color_tag(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        color_tag = _parse_color_tag(d.pop("colorTag", UNSET))


        _owner_id = d.pop("ownerId", UNSET)
        owner_id: UUID | Unset
        if isinstance(_owner_id,  Unset):
            owner_id = UNSET
        else:
            owner_id = UUID(_owner_id)




        is_archived = d.pop("isArchived", UNSET)

        sort_order = d.pop("sortOrder", UNSET)

        task_count = d.pop("taskCount", UNSET)

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        def _parse_group_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                group_id_type_0 = UUID(data)



                return group_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        group_id = _parse_group_id(d.pop("groupId", UNSET))


        is_pinned = d.pop("isPinned", UNSET)

        def _parse_pin_sort_order(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        pin_sort_order = _parse_pin_sort_order(d.pop("pinSortOrder", UNSET))


        overdue_count = d.pop("overdueCount", UNSET)

        def _parse_health(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        health = _parse_health(d.pop("health", UNSET))


        def _parse_lead_user_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                lead_user_id_type_0 = UUID(data)



                return lead_user_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        lead_user_id = _parse_lead_user_id(d.pop("leadUserId", UNSET))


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


        is_template = d.pop("isTemplate", UNSET)

        unassigned_count = d.pop("unassignedCount", UNSET)

        open_count = d.pop("openCount", UNSET)

        done_count = d.pop("doneCount", UNSET)

        def _parse_last_activity_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_activity_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_activity_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_activity_at = _parse_last_activity_at(d.pop("lastActivityAt", UNSET))


        is_project = d.pop("isProject", UNSET)

        def _parse_project_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        project_status = _parse_project_status(d.pop("projectStatus", UNSET))


        requires_review = d.pop("requiresReview", UNSET)

        task_list_dto = cls(
            id=id,
            name=name,
            color_tag=color_tag,
            owner_id=owner_id,
            is_archived=is_archived,
            sort_order=sort_order,
            task_count=task_count,
            created_at=created_at,
            group_id=group_id,
            is_pinned=is_pinned,
            pin_sort_order=pin_sort_order,
            overdue_count=overdue_count,
            health=health,
            lead_user_id=lead_user_id,
            due_at=due_at,
            is_template=is_template,
            unassigned_count=unassigned_count,
            open_count=open_count,
            done_count=done_count,
            last_activity_at=last_activity_at,
            is_project=is_project,
            project_status=project_status,
            requires_review=requires_review,
        )

        return task_list_dto

