from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="ActionDiscountBaseSettingsDto")



@_attrs_define
class ActionDiscountBaseSettingsDto:
    

    action_discount_base: None | str





    def to_dict(self) -> dict[str, Any]:
        action_discount_base: None | str
        action_discount_base = self.action_discount_base


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "actionDiscountBase": action_discount_base,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_action_discount_base(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        action_discount_base = _parse_action_discount_base(d.pop("actionDiscountBase"))


        action_discount_base_settings_dto = cls(
            action_discount_base=action_discount_base,
        )

        return action_discount_base_settings_dto

