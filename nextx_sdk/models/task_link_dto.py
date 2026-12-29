from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="TaskLinkDto")



@_attrs_define
class TaskLinkDto:
    

    entity_type: None | str | Unset = UNSET
    """ Loại bản ghi được gắn """
    entity_id: UUID | Unset = UNSET
    """ Id bản ghi được gắn """
    label: None | str | Unset = UNSET
    """ Nhãn hiển thị """
    target_state: None | str | Unset = UNSET
    """ Trạng thái bản ghi được gắn """





    def to_dict(self) -> dict[str, Any]:
        entity_type: None | str | Unset
        if isinstance(self.entity_type, Unset):
            entity_type = UNSET
        else:
            entity_type = self.entity_type

        entity_id: str | Unset = UNSET
        if not isinstance(self.entity_id, Unset):
            entity_id = str(self.entity_id)

        label: None | str | Unset
        if isinstance(self.label, Unset):
            label = UNSET
        else:
            label = self.label

        target_state: None | str | Unset
        if isinstance(self.target_state, Unset):
            target_state = UNSET
        else:
            target_state = self.target_state


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if entity_type is not UNSET:
            field_dict["entityType"] = entity_type
        if entity_id is not UNSET:
            field_dict["entityId"] = entity_id
        if label is not UNSET:
            field_dict["label"] = label
        if target_state is not UNSET:
            field_dict["targetState"] = target_state

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_entity_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        entity_type = _parse_entity_type(d.pop("entityType", UNSET))


        _entity_id = d.pop("entityId", UNSET)
        entity_id: UUID | Unset
        if isinstance(_entity_id,  Unset):
            entity_id = UNSET
        else:
            entity_id = UUID(_entity_id)




        def _parse_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        label = _parse_label(d.pop("label", UNSET))


        def _parse_target_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        target_state = _parse_target_state(d.pop("targetState", UNSET))


        task_link_dto = cls(
            entity_type=entity_type,
            entity_id=entity_id,
            label=label,
            target_state=target_state,
        )

        return task_link_dto

