from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.service_frequency_item_dto import ServiceFrequencyItemDto





T = TypeVar("T", bound="ServiceFrequencyReportDto")



@_attrs_define
class ServiceFrequencyReportDto:
    

    items: list[ServiceFrequencyItemDto] | None
    """ Danh sách các dòng """
    total_checkins: int
    total_revenue: float
    """ Tổng doanh thu, VND """





    def to_dict(self) -> dict[str, Any]:
        from ..models.service_frequency_item_dto import ServiceFrequencyItemDto # noqa: PLC0415
        items: list[dict[str, Any]] | None
        if isinstance(self.items, list):
            items = []
            for items_type_0_item_data in self.items:
                items_type_0_item = items_type_0_item_data.to_dict()
                items.append(items_type_0_item)


        else:
            items = self.items

        total_checkins = self.total_checkins

        total_revenue = self.total_revenue


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "items": items,
            "totalCheckins": total_checkins,
            "totalRevenue": total_revenue,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.service_frequency_item_dto import ServiceFrequencyItemDto # noqa: PLC0415
        d = dict(src_dict)
        def _parse_items(data: object) -> list[ServiceFrequencyItemDto] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                items_type_0 = []
                _items_type_0 = data
                for items_type_0_item_data in (_items_type_0):
                    items_type_0_item = ServiceFrequencyItemDto.from_dict(items_type_0_item_data)



                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ServiceFrequencyItemDto] | None, data)

        items = _parse_items(d.pop("items"))


        total_checkins = d.pop("totalCheckins")

        total_revenue = d.pop("totalRevenue")

        service_frequency_report_dto = cls(
            items=items,
            total_checkins=total_checkins,
            total_revenue=total_revenue,
        )

        return service_frequency_report_dto

