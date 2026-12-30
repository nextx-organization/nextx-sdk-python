from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.registrations_by_period_dto_group_by import check_registrations_by_period_dto_group_by
from ..models.registrations_by_period_dto_group_by import RegistrationsByPeriodDtoGroupBy
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.registration_period_point_dto import RegistrationPeriodPointDto





T = TypeVar("T", bound="RegistrationsByPeriodDto")



@_attrs_define
class RegistrationsByPeriodDto:
    

    group_by: RegistrationsByPeriodDtoGroupBy
    """ Cách gộp số liệu, tuỳ báo cáo: month, quarter, year hoặc service """
    from_: datetime.date
    """ Từ ngày """
    to: datetime.date
    """ Đến ngày """
    total: int
    """ Tổng cộng """
    series: list[RegistrationPeriodPointDto] | None
    """ Ký hiệu """





    def to_dict(self) -> dict[str, Any]:
        from ..models.registration_period_point_dto import RegistrationPeriodPointDto # noqa: PLC0415
        group_by: str = self.group_by

        from_ = self.from_.isoformat()

        to = self.to.isoformat()

        total = self.total

        series: list[dict[str, Any]] | None
        if isinstance(self.series, list):
            series = []
            for series_type_0_item_data in self.series:
                series_type_0_item = series_type_0_item_data.to_dict()
                series.append(series_type_0_item)


        else:
            series = self.series


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "groupBy": group_by,
            "from": from_,
            "to": to,
            "total": total,
            "series": series,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.registration_period_point_dto import RegistrationPeriodPointDto # noqa: PLC0415
        d = dict(src_dict)
        group_by = check_registrations_by_period_dto_group_by(d.pop("groupBy"))




        from_ = datetime.date.fromisoformat(d.pop("from"))




        to = datetime.date.fromisoformat(d.pop("to"))




        total = d.pop("total")

        def _parse_series(data: object) -> list[RegistrationPeriodPointDto] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                series_type_0 = []
                _series_type_0 = data
                for series_type_0_item_data in (_series_type_0):
                    series_type_0_item = RegistrationPeriodPointDto.from_dict(series_type_0_item_data)



                    series_type_0.append(series_type_0_item)

                return series_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RegistrationPeriodPointDto] | None, data)

        series = _parse_series(d.pop("series"))


        registrations_by_period_dto = cls(
            group_by=group_by,
            from_=from_,
            to=to,
            total=total,
            series=series,
        )

        return registrations_by_period_dto

