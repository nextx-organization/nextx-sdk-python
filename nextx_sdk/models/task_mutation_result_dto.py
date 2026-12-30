from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.task_warning_dto import TaskWarningDto





T = TypeVar("T", bound="TaskMutationResultDto")



@_attrs_define
class TaskMutationResultDto:
    

    task_id: UUID | Unset = UNSET
    """ Id việc """
    warning: TaskWarningDto | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.task_warning_dto import TaskWarningDto # noqa: PLC0415
        task_id: str | Unset = UNSET
        if not isinstance(self.task_id, Unset):
            task_id = str(self.task_id)

        warning: dict[str, Any] | Unset = UNSET
        if not isinstance(self.warning, Unset):
            warning = self.warning.to_dict()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if task_id is not UNSET:
            field_dict["taskId"] = task_id
        if warning is not UNSET:
            field_dict["warning"] = warning

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.task_warning_dto import TaskWarningDto # noqa: PLC0415
        d = dict(src_dict)
        _task_id = d.pop("taskId", UNSET)
        task_id: UUID | Unset
        if isinstance(_task_id,  Unset):
            task_id = UNSET
        else:
            task_id = UUID(_task_id)




        _warning = d.pop("warning", UNSET)
        warning: TaskWarningDto | Unset
        if isinstance(_warning,  Unset):
            warning = UNSET
        else:
            warning = TaskWarningDto.from_dict(_warning)




        task_mutation_result_dto = cls(
            task_id=task_id,
            warning=warning,
        )

        return task_mutation_result_dto

