from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.service_frequency_trend_dto import ServiceFrequencyTrendDto





T = TypeVar("T", bound="ServiceFrequencyItemDto")



@_attrs_define
class ServiceFrequencyItemDto:
    

    service_code: None | str
    """ Mã dịch vụ """
    service_group: None | str
    checkin_count: int
    """ Số lượt vào """
    revenue_amount: float
    percentage_of_total: float
    service_display_name: None | str | Unset = UNSET
    trend: list[ServiceFrequencyTrendDto] | None | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.service_frequency_trend_dto import ServiceFrequencyTrendDto # noqa: PLC0415
        service_code: None | str
        service_code = self.service_code

        service_group: None | str
        service_group = self.service_group

        checkin_count = self.checkin_count

        revenue_amount = self.revenue_amount

        percentage_of_total = self.percentage_of_total

        service_display_name: None | str | Unset
        if isinstance(self.service_display_name, Unset):
            service_display_name = UNSET
        else:
            service_display_name = self.service_display_name

        trend: list[dict[str, Any]] | None | Unset
        if isinstance(self.trend, Unset):
            trend = UNSET
        elif isinstance(self.trend, list):
            trend = []
            for trend_type_0_item_data in self.trend:
                trend_type_0_item = trend_type_0_item_data.to_dict()
                trend.append(trend_type_0_item)


        else:
            trend = self.trend


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "serviceCode": service_code,
            "serviceGroup": service_group,
            "checkinCount": checkin_count,
            "revenueAmount": revenue_amount,
            "percentageOfTotal": percentage_of_total,
        })
        if service_display_name is not UNSET:
            field_dict["serviceDisplayName"] = service_display_name
        if trend is not UNSET:
            field_dict["trend"] = trend

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.service_frequency_trend_dto import ServiceFrequencyTrendDto # noqa: PLC0415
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


        checkin_count = d.pop("checkinCount")

        revenue_amount = d.pop("revenueAmount")

        percentage_of_total = d.pop("percentageOfTotal")

        def _parse_service_display_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        service_display_name = _parse_service_display_name(d.pop("serviceDisplayName", UNSET))


        def _parse_trend(data: object) -> list[ServiceFrequencyTrendDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                trend_type_0 = []
                _trend_type_0 = data
                for trend_type_0_item_data in (_trend_type_0):
                    trend_type_0_item = ServiceFrequencyTrendDto.from_dict(trend_type_0_item_data)



                    trend_type_0.append(trend_type_0_item)

                return trend_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ServiceFrequencyTrendDto] | None | Unset, data)

        trend = _parse_trend(d.pop("trend", UNSET))


        service_frequency_item_dto = cls(
            service_code=service_code,
            service_group=service_group,
            checkin_count=checkin_count,
            revenue_amount=revenue_amount,
            percentage_of_total=percentage_of_total,
            service_display_name=service_display_name,
            trend=trend,
        )

        return service_frequency_item_dto

