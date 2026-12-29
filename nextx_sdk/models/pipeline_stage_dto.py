from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="PipelineStageDto")



@_attrs_define
class PipelineStageDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    code: None | str | Unset = UNSET
    """ Mã """
    label_vi: None | str | Unset = UNSET
    label_en: None | str | Unset = UNSET
    color: None | str | Unset = UNSET
    """ Màu hiển thị """
    order: int | Unset = UNSET
    is_terminal: bool | Unset = UNSET
    terminal_kind: None | str | Unset = UNSET
    is_active: bool | Unset = UNSET
    """ Đang dùng """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        label_vi: None | str | Unset
        if isinstance(self.label_vi, Unset):
            label_vi = UNSET
        else:
            label_vi = self.label_vi

        label_en: None | str | Unset
        if isinstance(self.label_en, Unset):
            label_en = UNSET
        else:
            label_en = self.label_en

        color: None | str | Unset
        if isinstance(self.color, Unset):
            color = UNSET
        else:
            color = self.color

        order = self.order

        is_terminal = self.is_terminal

        terminal_kind: None | str | Unset
        if isinstance(self.terminal_kind, Unset):
            terminal_kind = UNSET
        else:
            terminal_kind = self.terminal_kind

        is_active = self.is_active


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if code is not UNSET:
            field_dict["code"] = code
        if label_vi is not UNSET:
            field_dict["labelVi"] = label_vi
        if label_en is not UNSET:
            field_dict["labelEn"] = label_en
        if color is not UNSET:
            field_dict["color"] = color
        if order is not UNSET:
            field_dict["order"] = order
        if is_terminal is not UNSET:
            field_dict["isTerminal"] = is_terminal
        if terminal_kind is not UNSET:
            field_dict["terminalKind"] = terminal_kind
        if is_active is not UNSET:
            field_dict["isActive"] = is_active

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        def _parse_label_vi(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        label_vi = _parse_label_vi(d.pop("labelVi", UNSET))


        def _parse_label_en(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        label_en = _parse_label_en(d.pop("labelEn", UNSET))


        def _parse_color(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        color = _parse_color(d.pop("color", UNSET))


        order = d.pop("order", UNSET)

        is_terminal = d.pop("isTerminal", UNSET)

        def _parse_terminal_kind(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        terminal_kind = _parse_terminal_kind(d.pop("terminalKind", UNSET))


        is_active = d.pop("isActive", UNSET)

        pipeline_stage_dto = cls(
            id=id,
            code=code,
            label_vi=label_vi,
            label_en=label_en,
            color=color,
            order=order,
            is_terminal=is_terminal,
            terminal_kind=terminal_kind,
            is_active=is_active,
        )

        return pipeline_stage_dto

