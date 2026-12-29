from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="RevenueByServiceFullItemDto")



@_attrs_define
class RevenueByServiceFullItemDto:
    

    service_code: None | str
    """ Mã dịch vụ """
    service_group: None | str
    revenue: float
    """ Doanh thu, VND """
    checkin_count: int
    """ Số lượt vào """
    percentage_of_total: float
    service_display_name: None | str | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        service_code: None | str
        service_code = self.service_code

        service_group: None | str
        service_group = self.service_group

        revenue = self.revenue

        checkin_count = self.checkin_count

        percentage_of_total = self.percentage_of_total

        service_display_name: None | str | Unset
        if isinstance(self.service_display_name, Unset):
            service_display_name = UNSET
        else:
            service_display_name = self.service_display_name


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "serviceCode": service_code,
            "serviceGroup": service_group,
            "revenue": revenue,
            "checkinCount": checkin_count,
            "percentageOfTotal": percentage_of_total,
        })
        if service_display_name is not UNSET:
            field_dict["serviceDisplayName"] = service_display_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_service_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        service_code = _parse_service_code(d.pop("serviceCode"))


        def _parse_service_group(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        service_group = _parse_service_group(d.pop("serviceGroup"))


        revenue = d.pop("revenue")

        checkin_count = d.pop("checkinCount")

        percentage_of_total = d.pop("percentageOfTotal")

        def _parse_service_display_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        service_display_name = _parse_service_display_name(d.pop("serviceDisplayName", UNSET))


        revenue_by_service_full_item_dto = cls(
            service_code=service_code,
            service_group=service_group,
            revenue=revenue,
            checkin_count=checkin_count,
            percentage_of_total=percentage_of_total,
            service_display_name=service_display_name,
        )

        return revenue_by_service_full_item_dto

