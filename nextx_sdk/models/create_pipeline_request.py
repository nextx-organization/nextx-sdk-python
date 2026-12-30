from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="CreatePipelineRequest")



@_attrs_define
class CreatePipelineRequest:
    

    name: None | str
    """ Tên """
    set_as_default: bool | Unset = UNSET
    """ Đặt làm quy trình mặc định """





    def to_dict(self) -> dict[str, Any]:
        name: None | str
        name = self.name

        set_as_default = self.set_as_default


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "name": name,
        })
        if set_as_default is not UNSET:
            field_dict["setAsDefault"] = set_as_default

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        set_as_default = d.pop("setAsDefault", UNSET)

        create_pipeline_request = cls(
            name=name,
            set_as_default=set_as_default,
        )

        return create_pipeline_request

