from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="ProgramStepDto")



@_attrs_define
class ProgramStepDto:
    

    id: UUID
    """ Id bản ghi """
    sort_order: int
    """ Thứ tự hiển thị """
    name: None | str
    """ Tên """
    step_type: None | str
    is_anchor: bool
    is_required: bool
    """ Bắt buộc """
    actor: None | str
    """ Người thực hiện """
    params_json: None | str
    due_day_from: int | None | Unset = UNSET
    due_day_to: int | None | Unset = UNSET
    guidance: None | str | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        sort_order = self.sort_order

        name: None | str
        name = self.name

        step_type: None | str
        step_type = self.step_type

        is_anchor = self.is_anchor

        is_required = self.is_required

        actor: None | str
        actor = self.actor

        params_json: None | str
        params_json = self.params_json

        due_day_from: int | None | Unset
        if isinstance(self.due_day_from, Unset):
            due_day_from = UNSET
        else:
            due_day_from = self.due_day_from

        due_day_to: int | None | Unset
        if isinstance(self.due_day_to, Unset):
            due_day_to = UNSET
        else:
            due_day_to = self.due_day_to

        guidance: None | str | Unset
        if isinstance(self.guidance, Unset):
            guidance = UNSET
        else:
            guidance = self.guidance


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "sortOrder": sort_order,
            "name": name,
            "stepType": step_type,
            "isAnchor": is_anchor,
            "isRequired": is_required,
            "actor": actor,
            "paramsJson": params_json,
        })
        if due_day_from is not UNSET:
            field_dict["dueDayFrom"] = due_day_from
        if due_day_to is not UNSET:
            field_dict["dueDayTo"] = due_day_to
        if guidance is not UNSET:
            field_dict["guidance"] = guidance

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        sort_order = d.pop("sortOrder")

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        def _parse_step_type(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        step_type = _parse_step_type(d.pop("stepType"))


        is_anchor = d.pop("isAnchor")

        is_required = d.pop("isRequired")

        def _parse_actor(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        actor = _parse_actor(d.pop("actor"))


        def _parse_params_json(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        params_json = _parse_params_json(d.pop("paramsJson"))


        def _parse_due_day_from(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        due_day_from = _parse_due_day_from(d.pop("dueDayFrom", UNSET))


        def _parse_due_day_to(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        due_day_to = _parse_due_day_to(d.pop("dueDayTo", UNSET))


        def _parse_guidance(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        guidance = _parse_guidance(d.pop("guidance", UNSET))


        program_step_dto = cls(
            id=id,
            sort_order=sort_order,
            name=name,
            step_type=step_type,
            is_anchor=is_anchor,
            is_required=is_required,
            actor=actor,
            params_json=params_json,
            due_day_from=due_day_from,
            due_day_to=due_day_to,
            guidance=guidance,
        )

        return program_step_dto

