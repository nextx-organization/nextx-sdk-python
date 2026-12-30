from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.checkins_by_period_dto_group_by import check_checkins_by_period_dto_group_by
from ..models.checkins_by_period_dto_group_by import CheckinsByPeriodDtoGroupBy
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.checkin_period_point_dto import CheckinPeriodPointDto





T = TypeVar("T", bound="CheckinsByPeriodDto")



@_attrs_define
class CheckinsByPeriodDto:
    

    group_by: CheckinsByPeriodDtoGroupBy
    """ Cách gộp số liệu, tuỳ báo cáo: month, quarter, year hoặc service """
    from_: datetime.date
    """ Từ ngày """
    to: datetime.date
    """ Đến ngày """
    total: int
    """ Tổng cộng """
    valid: int
    invalid: int
    series: list[CheckinPeriodPointDto] | None
    """ Ký hiệu """





    def to_dict(self) -> dict[str, Any]:
        from ..models.checkin_period_point_dto import CheckinPeriodPointDto # noqa: PLC0415
        group_by: str = self.group_by

        from_ = self.from_.isoformat()

        to = self.to.isoformat()

        total = self.total

        valid = self.valid

        invalid = self.invalid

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
            "valid": valid,
            "invalid": invalid,
            "series": series,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.checkin_period_point_dto import CheckinPeriodPointDto # noqa: PLC0415
        d = dict(src_dict)
        group_by = check_checkins_by_period_dto_group_by(d.pop("groupBy"))




        from_ = datetime.date.fromisoformat(d.pop("from"))




        to = datetime.date.fromisoformat(d.pop("to"))




        total = d.pop("total")

        valid = d.pop("valid")

        invalid = d.pop("invalid")

        def _parse_series(data: object) -> list[CheckinPeriodPointDto] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                series_type_0 = []
                _series_type_0 = data
                for series_type_0_item_data in (_series_type_0):
                    series_type_0_item = CheckinPeriodPointDto.from_dict(series_type_0_item_data)



                    series_type_0.append(series_type_0_item)

                return series_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CheckinPeriodPointDto] | None, data)

        series = _parse_series(d.pop("series"))


        checkins_by_period_dto = cls(
            group_by=group_by,
            from_=from_,
            to=to,
            total=total,
            valid=valid,
            invalid=invalid,
            series=series,
        )

        return checkins_by_period_dto

