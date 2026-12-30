from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.macro_action_dto_type import check_macro_action_dto_type
from ..models.macro_action_dto_type import MacroActionDtoType
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="MacroActionDto")



@_attrs_define
class MacroActionDto:
    

    type_: MacroActionDtoType | Unset = UNSET
    """ Loại việc """
    payload: None | str | Unset = UNSET
    """ Nội dung của việc, dạng chuỗi JSON """





    def to_dict(self) -> dict[str, Any]:
        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_


        payload: None | str | Unset
        if isinstance(self.payload, Unset):
            payload = UNSET
        else:
            payload = self.payload


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if type_ is not UNSET:
            field_dict["type"] = type_
        if payload is not UNSET:
            field_dict["payload"] = payload

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _type_ = d.pop("type", UNSET)
        type_: MacroActionDtoType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = check_macro_action_dto_type(_type_)




        def _parse_payload(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payload = _parse_payload(d.pop("payload", UNSET))


        macro_action_dto = cls(
            type_=type_,
            payload=payload,
        )

        return macro_action_dto

