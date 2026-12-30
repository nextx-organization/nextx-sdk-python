from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="BomNote")



@_attrs_define
class BomNote:
    

    text: None | str | Unset = UNSET
    """ Nội dung """
    after_line: int | Unset = UNSET
    """ Đặt sau dòng số """
    operation_no: int | None | Unset = UNSET
    """ Số công đoạn """





    def to_dict(self) -> dict[str, Any]:
        text: None | str | Unset
        if isinstance(self.text, Unset):
            text = UNSET
        else:
            text = self.text

        after_line = self.after_line

        operation_no: int | None | Unset
        if isinstance(self.operation_no, Unset):
            operation_no = UNSET
        else:
            operation_no = self.operation_no


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if text is not UNSET:
            field_dict["text"] = text
        if after_line is not UNSET:
            field_dict["afterLine"] = after_line
        if operation_no is not UNSET:
            field_dict["operationNo"] = operation_no

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_text(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        text = _parse_text(d.pop("text", UNSET))


        after_line = d.pop("afterLine", UNSET)

        def _parse_operation_no(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        operation_no = _parse_operation_no(d.pop("operationNo", UNSET))


        bom_note = cls(
            text=text,
            after_line=after_line,
            operation_no=operation_no,
        )

        return bom_note

