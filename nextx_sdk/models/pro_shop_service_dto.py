from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="ProShopServiceDto")



@_attrs_define
class ProShopServiceDto:
    

    addon_id: UUID | Unset = UNSET
    """ Id dịch vụ thêm """
    code: None | str | Unset = UNSET
    """ Mã """
    name: None | str | Unset = UNSET
    """ Tên """
    unit_price: float | Unset = UNSET
    """ Đơn giá, VND """
    vat_percent: float | None | Unset = UNSET
    """ Thuế suất GTGT, % """
    unit: None | str | Unset = UNSET
    """ Đơn vị tính """
    list_price: float | Unset = UNSET
    """ Giá niêm yết, VND """
    is_vat_included: bool | Unset = UNSET
    """ Giá đã gồm thuế chưa """
    group_name: None | str | Unset = UNSET
    """ Tên nhóm """





    def to_dict(self) -> dict[str, Any]:
        addon_id: str | Unset = UNSET
        if not isinstance(self.addon_id, Unset):
            addon_id = str(self.addon_id)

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

        unit_price = self.unit_price

        vat_percent: float | None | Unset
        if isinstance(self.vat_percent, Unset):
            vat_percent = UNSET
        else:
            vat_percent = self.vat_percent

        unit: None | str | Unset
        if isinstance(self.unit, Unset):
            unit = UNSET
        else:
            unit = self.unit

        list_price = self.list_price

        is_vat_included = self.is_vat_included

        group_name: None | str | Unset
        if isinstance(self.group_name, Unset):
            group_name = UNSET
        else:
            group_name = self.group_name


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if addon_id is not UNSET:
            field_dict["addonId"] = addon_id
        if code is not UNSET:
            field_dict["code"] = code
        if name is not UNSET:
            field_dict["name"] = name
        if unit_price is not UNSET:
            field_dict["unitPrice"] = unit_price
        if vat_percent is not UNSET:
            field_dict["vatPercent"] = vat_percent
        if unit is not UNSET:
            field_dict["unit"] = unit
        if list_price is not UNSET:
            field_dict["listPrice"] = list_price
        if is_vat_included is not UNSET:
            field_dict["isVatIncluded"] = is_vat_included
        if group_name is not UNSET:
            field_dict["groupName"] = group_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _addon_id = d.pop("addonId", UNSET)
        addon_id: UUID | Unset
        if isinstance(_addon_id,  Unset):
            addon_id = UNSET
        else:
            addon_id = UUID(_addon_id)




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


        unit_price = d.pop("unitPrice", UNSET)

        def _parse_vat_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        vat_percent = _parse_vat_percent(d.pop("vatPercent", UNSET))


        def _parse_unit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit = _parse_unit(d.pop("unit", UNSET))


        list_price = d.pop("listPrice", UNSET)

        is_vat_included = d.pop("isVatIncluded", UNSET)

        def _parse_group_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        group_name = _parse_group_name(d.pop("groupName", UNSET))


        pro_shop_service_dto = cls(
            addon_id=addon_id,
            code=code,
            name=name,
            unit_price=unit_price,
            vat_percent=vat_percent,
            unit=unit,
            list_price=list_price,
            is_vat_included=is_vat_included,
            group_name=group_name,
        )

        return pro_shop_service_dto

