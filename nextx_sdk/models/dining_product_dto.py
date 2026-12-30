from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="DiningProductDto")



@_attrs_define
class DiningProductDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    code: None | str | Unset = UNSET
    """ Mã """
    name: None | str | Unset = UNSET
    """ Tên """
    price: float | Unset = UNSET
    """ Giá, VND """
    tax_rate: float | Unset = UNSET
    """ Thuế suất, % """
    price_includes_tax: bool | Unset = UNSET
    """ Giá đã gồm thuế """
    unit: None | str | Unset = UNSET
    """ Đơn vị tính """
    stock: float | Unset = UNSET
    """ Tồn theo chi nhánh """
    is_service: bool | Unset = UNSET
    """ Là dịch vụ """
    used_by: list[str] | None | Unset = UNSET
    """ Đang gắn với các món """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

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

        price = self.price

        tax_rate = self.tax_rate

        price_includes_tax = self.price_includes_tax

        unit: None | str | Unset
        if isinstance(self.unit, Unset):
            unit = UNSET
        else:
            unit = self.unit

        stock = self.stock

        is_service = self.is_service

        used_by: list[str] | None | Unset
        if isinstance(self.used_by, Unset):
            used_by = UNSET
        elif isinstance(self.used_by, list):
            used_by = self.used_by


        else:
            used_by = self.used_by


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if code is not UNSET:
            field_dict["code"] = code
        if name is not UNSET:
            field_dict["name"] = name
        if price is not UNSET:
            field_dict["price"] = price
        if tax_rate is not UNSET:
            field_dict["taxRate"] = tax_rate
        if price_includes_tax is not UNSET:
            field_dict["priceIncludesTax"] = price_includes_tax
        if unit is not UNSET:
            field_dict["unit"] = unit
        if stock is not UNSET:
            field_dict["stock"] = stock
        if is_service is not UNSET:
            field_dict["isService"] = is_service
        if used_by is not UNSET:
            field_dict["usedBy"] = used_by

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


        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        price = d.pop("price", UNSET)

        tax_rate = d.pop("taxRate", UNSET)

        price_includes_tax = d.pop("priceIncludesTax", UNSET)

        def _parse_unit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit = _parse_unit(d.pop("unit", UNSET))


        stock = d.pop("stock", UNSET)

        is_service = d.pop("isService", UNSET)

        def _parse_used_by(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                used_by_type_0 = cast(list[str], data)

                return used_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        used_by = _parse_used_by(d.pop("usedBy", UNSET))


        dining_product_dto = cls(
            id=id,
            code=code,
            name=name,
            price=price,
            tax_rate=tax_rate,
            price_includes_tax=price_includes_tax,
            unit=unit,
            stock=stock,
            is_service=is_service,
            used_by=used_by,
        )

        return dining_product_dto

