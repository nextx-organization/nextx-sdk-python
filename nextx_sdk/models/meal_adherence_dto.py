from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="MealAdherenceDto")



@_attrs_define
class MealAdherenceDto:
    

    plan_id: UUID
    """ Id thực đơn """
    from_: datetime.date
    """ Từ ngày """
    to: datetime.date
    """ Đến ngày """
    total_days: int
    """ Tổng số ngày """
    reported_same: int
    """ Số ngày ăn đúng thực đơn """
    reported_different: int
    """ Số ngày ăn khác thực đơn """
    not_reported: int
    """ Số ngày chưa báo """
    adherence_rate: float
    """ Tỷ lệ làm theo, % """





    def to_dict(self) -> dict[str, Any]:
        plan_id = str(self.plan_id)

        from_ = self.from_.isoformat()

        to = self.to.isoformat()

        total_days = self.total_days

        reported_same = self.reported_same

        reported_different = self.reported_different

        not_reported = self.not_reported

        adherence_rate = self.adherence_rate


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "planId": plan_id,
            "from": from_,
            "to": to,
            "totalDays": total_days,
            "reportedSame": reported_same,
            "reportedDifferent": reported_different,
            "notReported": not_reported,
            "adherenceRate": adherence_rate,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        plan_id = UUID(d.pop("planId"))




        from_ = datetime.date.fromisoformat(d.pop("from"))




        to = datetime.date.fromisoformat(d.pop("to"))




        total_days = d.pop("totalDays")

        reported_same = d.pop("reportedSame")

        reported_different = d.pop("reportedDifferent")

        not_reported = d.pop("notReported")

        adherence_rate = d.pop("adherenceRate")

        meal_adherence_dto = cls(
            plan_id=plan_id,
            from_=from_,
            to=to,
            total_days=total_days,
            reported_same=reported_same,
            reported_different=reported_different,
            not_reported=not_reported,
            adherence_rate=adherence_rate,
        )

        return meal_adherence_dto

