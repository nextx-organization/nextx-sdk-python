from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="AutoRenewCancelDto")



@_attrs_define
class AutoRenewCancelDto:
    

    mode: None | str
    """ Chế độ """





    def to_dict(self) -> dict[str, Any]:
        mode: None | str
        mode = self.mode


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "mode": mode,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_mode(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        mode = _parse_mode(d.pop("mode"))


        auto_renew_cancel_dto = cls(
            mode=mode,
        )

        return auto_renew_cancel_dto

