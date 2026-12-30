from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="QuotationSection")



@_attrs_define
class QuotationSection:
    

    key: None | str
    """ Mã """
    name: None | str
    """ Tên """
    billing_type: None | str
    """ Cách thu tiền của nhóm dòng: `ONCE` một lần, `ANNUAL` hằng năm """
    description: None | str | Unset = UNSET
    """ Mô tả """





    def to_dict(self) -> dict[str, Any]:
        key: None | str
        key = self.key

        name: None | str
        name = self.name

        billing_type: None | str
        billing_type = self.billing_type

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "key": key,
            "name": name,
            "billingType": billing_type,
        })
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_key(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        key = _parse_key(d.pop("key"))


        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        def _parse_billing_type(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        billing_type = _parse_billing_type(d.pop("billingType"))


        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        quotation_section = cls(
            key=key,
            name=name,
            billing_type=billing_type,
            description=description,
        )

        return quotation_section

