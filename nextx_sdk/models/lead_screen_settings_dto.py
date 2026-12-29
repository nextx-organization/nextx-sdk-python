from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="LeadScreenSettingsDto")



@_attrs_define
class LeadScreenSettingsDto:
    

    keep_closed_days: int | Unset = UNSET
    """ Số ngày giữ khách đã chốt trong màn Lead, 1 đến 365; chỉ dùng khi `mode` là `keep_closed` """
    mode: None | str | Unset = UNSET
    """ Chế độ """
    hide_customers_menu: bool | Unset = UNSET
    """ Ẩn mục Khách hàng; chỉ dùng khi `mode` là `all` """





    def to_dict(self) -> dict[str, Any]:
        keep_closed_days = self.keep_closed_days

        mode: None | str | Unset
        if isinstance(self.mode, Unset):
            mode = UNSET
        else:
            mode = self.mode

        hide_customers_menu = self.hide_customers_menu


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if keep_closed_days is not UNSET:
            field_dict["keepClosedDays"] = keep_closed_days
        if mode is not UNSET:
            field_dict["mode"] = mode
        if hide_customers_menu is not UNSET:
            field_dict["hideCustomersMenu"] = hide_customers_menu

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        keep_closed_days = d.pop("keepClosedDays", UNSET)

        def _parse_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mode = _parse_mode(d.pop("mode", UNSET))


        hide_customers_menu = d.pop("hideCustomersMenu", UNSET)

        lead_screen_settings_dto = cls(
            keep_closed_days=keep_closed_days,
            mode=mode,
            hide_customers_menu=hide_customers_menu,
        )

        return lead_screen_settings_dto

