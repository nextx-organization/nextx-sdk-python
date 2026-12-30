from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="TaskGoalNameDto")



@_attrs_define
class TaskGoalNameDto:
    

    task_id: UUID | Unset = UNSET
    """ Id việc """
    objective_id: UUID | Unset = UNSET
    """ Id mục tiêu """
    name: None | str | Unset = UNSET
    """ Tên """





    def to_dict(self) -> dict[str, Any]:
        task_id: str | Unset = UNSET
        if not isinstance(self.task_id, Unset):
            task_id = str(self.task_id)

        objective_id: str | Unset = UNSET
        if not isinstance(self.objective_id, Unset):
            objective_id = str(self.objective_id)

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if task_id is not UNSET:
            field_dict["taskId"] = task_id
        if objective_id is not UNSET:
            field_dict["objectiveId"] = objective_id
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _task_id = d.pop("taskId", UNSET)
        task_id: UUID | Unset
        if isinstance(_task_id,  Unset):
            task_id = UNSET
        else:
            task_id = UUID(_task_id)




        _objective_id = d.pop("objectiveId", UNSET)
        objective_id: UUID | Unset
        if isinstance(_objective_id,  Unset):
            objective_id = UNSET
        else:
            objective_id = UUID(_objective_id)




        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        task_goal_name_dto = cls(
            task_id=task_id,
            objective_id=objective_id,
            name=name,
        )

        return task_goal_name_dto

