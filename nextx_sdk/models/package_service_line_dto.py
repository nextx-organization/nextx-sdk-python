from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="PackageServiceLineDto")



@_attrs_define
class PackageServiceLineDto:
    

    service_code: None | str
    """ Mã dịch vụ """
    sort_order: int
    """ Thứ tự hiển thị """
    unit_price: float | None | Unset = UNSET
    """ Đơn giá, VND """
    session_count: int | None | Unset = UNSET
    """ Số buổi """





    def to_dict(self) -> dict[str, Any]:
        service_code: None | str
        service_code = self.service_code

        sort_order = self.sort_order

        unit_price: float | None | Unset
        if isinstance(self.unit_price, Unset):
            unit_price = UNSET
        else:
            unit_price = self.unit_price

        session_count: int | None | Unset
        if isinstance(self.session_count, Unset):
            session_count = UNSET
        else:
            session_count = self.session_count


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "serviceCode": service_code,
            "sortOrder": sort_order,
        })
        if unit_price is not UNSET:
            field_dict["unitPrice"] = unit_price
        if session_count is not UNSET:
            field_dict["sessionCount"] = session_count

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_service_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        service_code = _parse_service_code(d.pop("serviceCode"))


        sort_order = d.pop("sortOrder")

        def _parse_unit_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        unit_price = _parse_unit_price(d.pop("unitPrice", UNSET))


        def _parse_session_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        session_count = _parse_session_count(d.pop("sessionCount", UNSET))


        package_service_line_dto = cls(
            service_code=service_code,
            sort_order=sort_order,
            unit_price=unit_price,
            session_count=session_count,
        )

        return package_service_line_dto

