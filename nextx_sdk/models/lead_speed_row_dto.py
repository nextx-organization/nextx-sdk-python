from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="LeadSpeedRowDto")



@_attrs_define
class LeadSpeedRowDto:
    

    key: None | str | Unset = UNSET
    """ Mã """
    leads: int | Unset = UNSET
    """ Số lead """
    untouched: int | Unset = UNSET
    median_minutes_to_first_touch: float | None | Unset = UNSET
    overdue: int | Unset = UNSET
    """ `true` chỉ lấy mục quá hạn """
    paying: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        key: None | str | Unset
        if isinstance(self.key, Unset):
            key = UNSET
        else:
            key = self.key

        leads = self.leads

        untouched = self.untouched

        median_minutes_to_first_touch: float | None | Unset
        if isinstance(self.median_minutes_to_first_touch, Unset):
            median_minutes_to_first_touch = UNSET
        else:
            median_minutes_to_first_touch = self.median_minutes_to_first_touch

        overdue = self.overdue

        paying = self.paying


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if key is not UNSET:
            field_dict["key"] = key
        if leads is not UNSET:
            field_dict["leads"] = leads
        if untouched is not UNSET:
            field_dict["untouched"] = untouched
        if median_minutes_to_first_touch is not UNSET:
            field_dict["medianMinutesToFirstTouch"] = median_minutes_to_first_touch
        if overdue is not UNSET:
            field_dict["overdue"] = overdue
        if paying is not UNSET:
            field_dict["paying"] = paying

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


        leads = d.pop("leads", UNSET)

        untouched = d.pop("untouched", UNSET)

        def _parse_median_minutes_to_first_touch(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        median_minutes_to_first_touch = _parse_median_minutes_to_first_touch(d.pop("medianMinutesToFirstTouch", UNSET))


        overdue = d.pop("overdue", UNSET)

        paying = d.pop("paying", UNSET)

        lead_speed_row_dto = cls(
            key=key,
            leads=leads,
            untouched=untouched,
            median_minutes_to_first_touch=median_minutes_to_first_touch,
            overdue=overdue,
            paying=paying,
        )

        return lead_speed_row_dto

