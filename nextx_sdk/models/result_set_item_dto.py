from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.result_set_item_dto_action import check_result_set_item_dto_action
from ..models.result_set_item_dto_action import ResultSetItemDtoAction
from typing import cast






T = TypeVar("T", bound="ResultSetItemDto")



@_attrs_define
class ResultSetItemDto:
    

    code: None | str
    """ Mã """
    label: None | str
    """ Nhãn hiển thị """
    action: ResultSetItemDtoAction





    def to_dict(self) -> dict[str, Any]:
        code: None | str
        code = self.code

        label: None | str
        label = self.label

        action: str = self.action


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "code": code,
            "label": label,
            "action": action,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        code = _parse_code(d.pop("code"))


        def _parse_label(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        label = _parse_label(d.pop("label"))


        action = check_result_set_item_dto_action(d.pop("action"))




        result_set_item_dto = cls(
            code=code,
            label=label,
            action=action,
        )

        return result_set_item_dto

