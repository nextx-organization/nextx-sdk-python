from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="SupportGroupRowDto")



@_attrs_define
class SupportGroupRowDto:
    

    key: None | str | Unset = UNSET
    """ Mã """
    created: int | Unset = UNSET
    """ Số đã tạo """
    resolved: int | Unset = UNSET
    """ Số phiếu đã xử lý """
    backlog: int | Unset = UNSET
    """ Số phiếu còn tồn """
    median_first_response_hours: float | None | Unset = UNSET
    """ Thời gian phản hồi đầu, trung vị theo giờ """
    median_resolution_hours: float | None | Unset = UNSET
    """ Thời gian xử lý xong, trung vị theo giờ """
    sla_met_rate: float | Unset = UNSET
    """ Tỷ lệ đúng hạn cam kết, % """





    def to_dict(self) -> dict[str, Any]:
        key: None | str | Unset
        if isinstance(self.key, Unset):
            key = UNSET
        else:
            key = self.key

        created = self.created

        resolved = self.resolved

        backlog = self.backlog

        median_first_response_hours: float | None | Unset
        if isinstance(self.median_first_response_hours, Unset):
            median_first_response_hours = UNSET
        else:
            median_first_response_hours = self.median_first_response_hours

        median_resolution_hours: float | None | Unset
        if isinstance(self.median_resolution_hours, Unset):
            median_resolution_hours = UNSET
        else:
            median_resolution_hours = self.median_resolution_hours

        sla_met_rate = self.sla_met_rate


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if key is not UNSET:
            field_dict["key"] = key
        if created is not UNSET:
            field_dict["created"] = created
        if resolved is not UNSET:
            field_dict["resolved"] = resolved
        if backlog is not UNSET:
            field_dict["backlog"] = backlog
        if median_first_response_hours is not UNSET:
            field_dict["medianFirstResponseHours"] = median_first_response_hours
        if median_resolution_hours is not UNSET:
            field_dict["medianResolutionHours"] = median_resolution_hours
        if sla_met_rate is not UNSET:
            field_dict["slaMetRate"] = sla_met_rate

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        key = _parse_key(d.pop("key", UNSET))


        created = d.pop("created", UNSET)

        resolved = d.pop("resolved", UNSET)

        backlog = d.pop("backlog", UNSET)

        def _parse_median_first_response_hours(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        median_first_response_hours = _parse_median_first_response_hours(d.pop("medianFirstResponseHours", UNSET))


        def _parse_median_resolution_hours(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        median_resolution_hours = _parse_median_resolution_hours(d.pop("medianResolutionHours", UNSET))


        sla_met_rate = d.pop("slaMetRate", UNSET)

        support_group_row_dto = cls(
            key=key,
            created=created,
            resolved=resolved,
            backlog=backlog,
            median_first_response_hours=median_first_response_hours,
            median_resolution_hours=median_resolution_hours,
            sla_met_rate=sla_met_rate,
        )

        return support_group_row_dto

