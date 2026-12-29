from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="TaskLinkInput")



@_attrs_define
class TaskLinkInput:
    

    entity_type: None | str
    """ Loại bản ghi được gắn """
    entity_id: UUID
    """ Id bản ghi được gắn """
    label: None | str | Unset = UNSET
    """ Nhãn hiển thị """





    def to_dict(self) -> dict[str, Any]:
        entity_type: None | str
        entity_type = self.entity_type

        entity_id = str(self.entity_id)

        label: None | str | Unset
        if isinstance(self.label, Unset):
            label = UNSET
        else:
            label = self.label


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "entityType": entity_type,
            "entityId": entity_id,
        })
        if label is not UNSET:
            field_dict["label"] = label

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_entity_type(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        entity_type = _parse_entity_type(d.pop("entityType"))


        entity_id = UUID(d.pop("entityId"))




        def _parse_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        label = _parse_label(d.pop("label", UNSET))


        task_link_input = cls(
            entity_type=entity_type,
            entity_id=entity_id,
            label=label,
        )

        return task_link_input

