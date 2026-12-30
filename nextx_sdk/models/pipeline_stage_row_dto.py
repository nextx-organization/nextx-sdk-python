from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="PipelineStageRowDto")



@_attrs_define
class PipelineStageRowDto:
    

    stage_id: UUID | Unset = UNSET
    """ Id bước """
    name: None | str | Unset = UNSET
    """ Tên """
    order_index: int | Unset = UNSET
    """ Thứ tự """
    count: int | Unset = UNSET
    """ Số lượng """
    value: float | Unset = UNSET
    """ Giá trị cơ hội ở giai đoạn này, VND """
    avg_age_days: float | Unset = UNSET
    """ Tuổi trung bình của cơ hội ở giai đoạn này, theo ngày """
    stalled: int | Unset = UNSET
    """ Số cơ hội hơn 14 ngày không có hoạt động """
    pass_through_rate: float | None | Unset = UNSET
    """ Tỷ lệ chuyển sang giai đoạn sau, % """





    def to_dict(self) -> dict[str, Any]:
        stage_id: str | Unset = UNSET
        if not isinstance(self.stage_id, Unset):
            stage_id = str(self.stage_id)

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        order_index = self.order_index

        count = self.count

        value = self.value

        avg_age_days = self.avg_age_days

        stalled = self.stalled

        pass_through_rate: float | None | Unset
        if isinstance(self.pass_through_rate, Unset):
            pass_through_rate = UNSET
        else:
            pass_through_rate = self.pass_through_rate


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if stage_id is not UNSET:
            field_dict["stageId"] = stage_id
        if name is not UNSET:
            field_dict["name"] = name
        if order_index is not UNSET:
            field_dict["orderIndex"] = order_index
        if count is not UNSET:
            field_dict["count"] = count
        if value is not UNSET:
            field_dict["value"] = value
        if avg_age_days is not UNSET:
            field_dict["avgAgeDays"] = avg_age_days
        if stalled is not UNSET:
            field_dict["stalled"] = stalled
        if pass_through_rate is not UNSET:
            field_dict["passThroughRate"] = pass_through_rate

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _stage_id = d.pop("stageId", UNSET)
        stage_id: UUID | Unset
        if isinstance(_stage_id,  Unset):
            stage_id = UNSET
        else:
            stage_id = UUID(_stage_id)




        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        order_index = d.pop("orderIndex", UNSET)

        count = d.pop("count", UNSET)

        value = d.pop("value", UNSET)

        avg_age_days = d.pop("avgAgeDays", UNSET)

        stalled = d.pop("stalled", UNSET)

        def _parse_pass_through_rate(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        pass_through_rate = _parse_pass_through_rate(d.pop("passThroughRate", UNSET))


        pipeline_stage_row_dto = cls(
            stage_id=stage_id,
            name=name,
            order_index=order_index,
            count=count,
            value=value,
            avg_age_days=avg_age_days,
            stalled=stalled,
            pass_through_rate=pass_through_rate,
        )

        return pipeline_stage_row_dto

