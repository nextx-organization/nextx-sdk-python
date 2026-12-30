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






T = TypeVar("T", bound="PerformanceGoalDto")



@_attrs_define
class PerformanceGoalDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    cycle_id: None | Unset | UUID = UNSET
    """ Id kỳ đánh giá """
    employee_id: UUID | Unset = UNSET
    """ Id nhân viên """
    owner_type: None | str | Unset = UNSET
    """ Mục tiêu của ai: `Company` công ty, `Team` nhóm, `Individual` cá nhân """
    parent_goal_id: None | Unset | UUID = UNSET
    """ Id mục tiêu cấp trên """
    title: None | str | Unset = UNSET
    """ Tiêu đề """
    description: None | str | Unset = UNSET
    """ Mô tả """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    progress: int | Unset = UNSET
    """ Tiến độ, % """
    due_date: datetime.date | None | Unset = UNSET
    """ Ngày đến hạn """
    key_results_json: None | str | Unset = UNSET
    """ Các kết quả then chốt, dạng chuỗi JSON """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    updated_at: datetime.datetime | Unset = UNSET
    """ Thời điểm cập nhật gần nhất """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        cycle_id: None | str | Unset
        if isinstance(self.cycle_id, Unset):
            cycle_id = UNSET
        elif isinstance(self.cycle_id, UUID):
            cycle_id = str(self.cycle_id)
        else:
            cycle_id = self.cycle_id

        employee_id: str | Unset = UNSET
        if not isinstance(self.employee_id, Unset):
            employee_id = str(self.employee_id)

        owner_type: None | str | Unset
        if isinstance(self.owner_type, Unset):
            owner_type = UNSET
        else:
            owner_type = self.owner_type

        parent_goal_id: None | str | Unset
        if isinstance(self.parent_goal_id, Unset):
            parent_goal_id = UNSET
        elif isinstance(self.parent_goal_id, UUID):
            parent_goal_id = str(self.parent_goal_id)
        else:
            parent_goal_id = self.parent_goal_id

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

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        progress = self.progress

        due_date: None | str | Unset
        if isinstance(self.due_date, Unset):
            due_date = UNSET
        elif isinstance(self.due_date, datetime.date):
            due_date = self.due_date.isoformat()
        else:
            due_date = self.due_date

        key_results_json: None | str | Unset
        if isinstance(self.key_results_json, Unset):
            key_results_json = UNSET
        else:
            key_results_json = self.key_results_json

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if cycle_id is not UNSET:
            field_dict["cycleId"] = cycle_id
        if employee_id is not UNSET:
            field_dict["employeeId"] = employee_id
        if owner_type is not UNSET:
            field_dict["ownerType"] = owner_type
        if parent_goal_id is not UNSET:
            field_dict["parentGoalId"] = parent_goal_id
        if title is not UNSET:
            field_dict["title"] = title
        if description is not UNSET:
            field_dict["description"] = description
        if status is not UNSET:
            field_dict["status"] = status
        if progress is not UNSET:
            field_dict["progress"] = progress
        if due_date is not UNSET:
            field_dict["dueDate"] = due_date
        if key_results_json is not UNSET:
            field_dict["keyResultsJson"] = key_results_json
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at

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




        def _parse_cycle_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                cycle_id_type_0 = UUID(data)



                return cycle_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        cycle_id = _parse_cycle_id(d.pop("cycleId", UNSET))


        _employee_id = d.pop("employeeId", UNSET)
        employee_id: UUID | Unset
        if isinstance(_employee_id,  Unset):
            employee_id = UNSET
        else:
            employee_id = UUID(_employee_id)




        def _parse_owner_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        owner_type = _parse_owner_type(d.pop("ownerType", UNSET))


        def _parse_parent_goal_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                parent_goal_id_type_0 = UUID(data)



                return parent_goal_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        parent_goal_id = _parse_parent_goal_id(d.pop("parentGoalId", UNSET))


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


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        progress = d.pop("progress", UNSET)

        def _parse_due_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                due_date_type_0 = datetime.date.fromisoformat(data)



                return due_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        due_date = _parse_due_date(d.pop("dueDate", UNSET))


        def _parse_key_results_json(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        key_results_json = _parse_key_results_json(d.pop("keyResultsJson", UNSET))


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




        performance_goal_dto = cls(
            id=id,
            cycle_id=cycle_id,
            employee_id=employee_id,
            owner_type=owner_type,
            parent_goal_id=parent_goal_id,
            title=title,
            description=description,
            status=status,
            progress=progress,
            due_date=due_date,
            key_results_json=key_results_json,
            created_at=created_at,
            updated_at=updated_at,
        )

        return performance_goal_dto

