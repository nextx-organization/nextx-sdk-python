from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ContactProductInterest")



@_attrs_define
class ContactProductInterest:
    

    id: None | str
    """ Id bản ghi """
    name: None | str
    """ Tên """
    is_unsure: bool | Unset = UNSET
    """ Khách chưa chắc về nhu cầu """





    def to_dict(self) -> dict[str, Any]:
        id: None | str
        id = self.id

        name: None | str
        name = self.name

        is_unsure = self.is_unsure


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "name": name,
        })
        if is_unsure is not UNSET:
            field_dict["isUnsure"] = is_unsure

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        id = _parse_id(d.pop("id"))


        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        is_unsure = d.pop("isUnsure", UNSET)

        contact_product_interest = cls(
            id=id,
            name=name,
            is_unsure=is_unsure,
        )

        return contact_product_interest

