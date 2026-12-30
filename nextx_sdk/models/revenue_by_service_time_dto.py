from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.revenue_by_service_full_item_dto import RevenueByServiceFullItemDto





T = TypeVar("T", bound="RevenueByServiceTimeDto")



@_attrs_define
class RevenueByServiceTimeDto:
    

    period: datetime.date
    """ Kỳ """
    services: list[RevenueByServiceFullItemDto] | None
    """ Các dịch vụ """





    def to_dict(self) -> dict[str, Any]:
        from ..models.revenue_by_service_full_item_dto import RevenueByServiceFullItemDto # noqa: PLC0415
        period = self.period.isoformat()

        services: list[dict[str, Any]] | None
        if isinstance(self.services, list):
            services = []
            for services_type_0_item_data in self.services:
                services_type_0_item = services_type_0_item_data.to_dict()
                services.append(services_type_0_item)


        else:
            services = self.services


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "period": period,
            "services": services,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.revenue_by_service_full_item_dto import RevenueByServiceFullItemDto # noqa: PLC0415
        d = dict(src_dict)
        period = datetime.date.fromisoformat(d.pop("period"))




        def _parse_services(data: object) -> list[RevenueByServiceFullItemDto] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                services_type_0 = []
                _services_type_0 = data
                for services_type_0_item_data in (_services_type_0):
                    services_type_0_item = RevenueByServiceFullItemDto.from_dict(services_type_0_item_data)



                    services_type_0.append(services_type_0_item)

                return services_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RevenueByServiceFullItemDto] | None, data)

        services = _parse_services(d.pop("services"))


        revenue_by_service_time_dto = cls(
            period=period,
            services=services,
        )

        return revenue_by_service_time_dto

