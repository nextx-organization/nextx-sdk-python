from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="WorkoutAdherenceDto")



@_attrs_define
class WorkoutAdherenceDto:
    

    plan_id: UUID
    """ Id giáo án """
    from_: datetime.date
    """ Từ ngày """
    to: datetime.date
    """ Đến ngày """
    total_days: int
    """ Tổng số ngày """
    trained: int
    """ Số ngày tập đúng giáo án """
    replaced: int
    """ Số ngày tập bài khác """
    not_trained: int
    """ Số ngày không tập """
    rest_days: int
    """ Số ngày nghỉ theo giáo án """
    adherence_rate: float
    """ Tỷ lệ làm theo, % """





    def to_dict(self) -> dict[str, Any]:
        plan_id = str(self.plan_id)

        from_ = self.from_.isoformat()

        to = self.to.isoformat()

        total_days = self.total_days

        trained = self.trained

        replaced = self.replaced

        not_trained = self.not_trained

        rest_days = self.rest_days

        adherence_rate = self.adherence_rate


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "planId": plan_id,
            "from": from_,
            "to": to,
            "totalDays": total_days,
            "trained": trained,
            "replaced": replaced,
            "notTrained": not_trained,
            "restDays": rest_days,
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

        trained = d.pop("trained")

        replaced = d.pop("replaced")

        not_trained = d.pop("notTrained")

        rest_days = d.pop("restDays")

        adherence_rate = d.pop("adherenceRate")

        workout_adherence_dto = cls(
            plan_id=plan_id,
            from_=from_,
            to=to,
            total_days=total_days,
            trained=trained,
            replaced=replaced,
            not_trained=not_trained,
            rest_days=rest_days,
            adherence_rate=adherence_rate,
        )

        return workout_adherence_dto

