from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="WebFormStatsDayDto")



@_attrs_define
class WebFormStatsDayDto:
    

    date: None | str | Unset = UNSET
    """ Ngày """
    views: int | Unset = UNSET
    """ Số lượt xem """
    submissions: int | Unset = UNSET
    """ Số lượt gửi """





    def to_dict(self) -> dict[str, Any]:
        date: None | str | Unset
        if isinstance(self.date, Unset):
            date = UNSET
        else:
            date = self.date

        views = self.views

        submissions = self.submissions


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if date is not UNSET:
            field_dict["date"] = date
        if views is not UNSET:
            field_dict["views"] = views
        if submissions is not UNSET:
            field_dict["submissions"] = submissions

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_date(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        date = _parse_date(d.pop("date", UNSET))


        views = d.pop("views", UNSET)

        submissions = d.pop("submissions", UNSET)

        web_form_stats_day_dto = cls(
            date=date,
            views=views,
            submissions=submissions,
        )

        return web_form_stats_day_dto

