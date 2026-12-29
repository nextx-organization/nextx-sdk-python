from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="DirectiveProgressDto")



@_attrs_define
class DirectiveProgressDto:
    

    accepted_parts: int | Unset = UNSET
    """ Số phần đã nhận """
    done_tasks: int | Unset = UNSET
    """ Số việc đã xong """
    accepted_tasks: int | Unset = UNSET
    """ Số việc đã nhận """
    done: bool | Unset = UNSET
    """ Đã xong """





    def to_dict(self) -> dict[str, Any]:
        accepted_parts = self.accepted_parts

        done_tasks = self.done_tasks

        accepted_tasks = self.accepted_tasks

        done = self.done


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if accepted_parts is not UNSET:
            field_dict["acceptedParts"] = accepted_parts
        if done_tasks is not UNSET:
            field_dict["doneTasks"] = done_tasks
        if accepted_tasks is not UNSET:
            field_dict["acceptedTasks"] = accepted_tasks
        if done is not UNSET:
            field_dict["done"] = done

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        accepted_parts = d.pop("acceptedParts", UNSET)

        done_tasks = d.pop("doneTasks", UNSET)

        accepted_tasks = d.pop("acceptedTasks", UNSET)

        done = d.pop("done", UNSET)

        directive_progress_dto = cls(
            accepted_parts=accepted_parts,
            done_tasks=done_tasks,
            accepted_tasks=accepted_tasks,
            done=done,
        )

        return directive_progress_dto

