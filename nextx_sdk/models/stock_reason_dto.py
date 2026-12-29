from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="StockReasonDto")



@_attrs_define
class StockReasonDto:
    

    id: None | Unset | UUID = UNSET
    """ Id bản ghi """
    code: None | str | Unset = UNSET
    """ Mã """
    name: None | str | Unset = UNSET
    """ Tên """
    direction: None | str | Unset = UNSET
    """ Chiều """
    applicable_doc_types: list[str] | None | Unset = UNSET
    requires_approval: bool | Unset = UNSET
    accounting_label: None | str | Unset = UNSET
    is_system: bool | Unset = UNSET
    """ Có sẵn của hệ thống """
    is_active: bool | Unset = UNSET
    """ Đang dùng """





    def to_dict(self) -> dict[str, Any]:
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        elif isinstance(self.id, UUID):
            id = str(self.id)
        else:
            id = self.id

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        direction: None | str | Unset
        if isinstance(self.direction, Unset):
            direction = UNSET
        else:
            direction = self.direction

        applicable_doc_types: list[str] | None | Unset
        if isinstance(self.applicable_doc_types, Unset):
            applicable_doc_types = UNSET
        elif isinstance(self.applicable_doc_types, list):
            applicable_doc_types = self.applicable_doc_types


        else:
            applicable_doc_types = self.applicable_doc_types

        requires_approval = self.requires_approval

        accounting_label: None | str | Unset
        if isinstance(self.accounting_label, Unset):
            accounting_label = UNSET
        else:
            accounting_label = self.accounting_label

        is_system = self.is_system

        is_active = self.is_active


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if code is not UNSET:
            field_dict["code"] = code
        if name is not UNSET:
            field_dict["name"] = name
        if direction is not UNSET:
            field_dict["direction"] = direction
        if applicable_doc_types is not UNSET:
            field_dict["applicableDocTypes"] = applicable_doc_types
        if requires_approval is not UNSET:
            field_dict["requiresApproval"] = requires_approval
        if accounting_label is not UNSET:
            field_dict["accountingLabel"] = accounting_label
        if is_system is not UNSET:
            field_dict["isSystem"] = is_system
        if is_active is not UNSET:
            field_dict["isActive"] = is_active

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                id_type_0 = UUID(data)



                return id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        id = _parse_id(d.pop("id", UNSET))


        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_direction(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        direction = _parse_direction(d.pop("direction", UNSET))


        def _parse_applicable_doc_types(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                applicable_doc_types_type_0 = cast(list[str], data)

                return applicable_doc_types_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        applicable_doc_types = _parse_applicable_doc_types(d.pop("applicableDocTypes", UNSET))


        requires_approval = d.pop("requiresApproval", UNSET)

        def _parse_accounting_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        accounting_label = _parse_accounting_label(d.pop("accountingLabel", UNSET))


        is_system = d.pop("isSystem", UNSET)

        is_active = d.pop("isActive", UNSET)

        stock_reason_dto = cls(
            id=id,
            code=code,
            name=name,
            direction=direction,
            applicable_doc_types=applicable_doc_types,
            requires_approval=requires_approval,
            accounting_label=accounting_label,
            is_system=is_system,
            is_active=is_active,
        )

        return stock_reason_dto

