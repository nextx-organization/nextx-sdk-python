from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="ReportFunnelStageDto")



@_attrs_define
class ReportFunnelStageDto:
    

    stage_id: UUID | Unset = UNSET
    """ Id bước """
    name: None | str | Unset = UNSET
    """ Tên """
    color: None | str | Unset = UNSET
    """ Màu hiển thị """
    order_index: int | Unset = UNSET
    """ Thứ tự """
    count: int | Unset = UNSET
    """ Số lượng """
    value: float | Unset = UNSET
    """ Giá trị cơ hội ở giai đoạn này, VND """





    def to_dict(self) -> dict[str, Any]:
        stage_id: str | Unset = UNSET
        if not isinstance(self.stage_id, Unset):
            stage_id = str(self.stage_id)

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        color: None | str | Unset
        if isinstance(self.color, Unset):
            color = UNSET
        else:
            color = self.color

        order_index = self.order_index

        count = self.count

        value = self.value


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if stage_id is not UNSET:
            field_dict["stageId"] = stage_id
        if name is not UNSET:
            field_dict["name"] = name
        if color is not UNSET:
            field_dict["color"] = color
        if order_index is not UNSET:
            field_dict["orderIndex"] = order_index
        if count is not UNSET:
            field_dict["count"] = count
        if value is not UNSET:
            field_dict["value"] = value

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


        def _parse_color(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        color = _parse_color(d.pop("color", UNSET))


        order_index = d.pop("orderIndex", UNSET)

        count = d.pop("count", UNSET)

        value = d.pop("value", UNSET)

        report_funnel_stage_dto = cls(
            stage_id=stage_id,
            name=name,
            color=color,
            order_index=order_index,
            count=count,
            value=value,
        )

        return report_funnel_stage_dto

