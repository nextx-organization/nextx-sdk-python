from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="CheckinConfigDto")



@_attrs_define
class CheckinConfigDto:
    

    auto_select_if_single_source: bool | Unset = UNSET
    """ Tự chọn khi khách chỉ có một nguồn lượt """
    auto_confirm_after_seconds: int | Unset = UNSET
    """ Tự xác nhận sau số giây, `0` là không tự xác nhận """
    quick_pick_tiles: list[str] | None | Unset = UNSET
    """ Các ô chọn nhanh ở quầy """
    max_line_turns_per_day: int | Unset = UNSET
    """ Số lượt sân tập tối đa mỗi ngày, `0` là không giới hạn """
    max_teetime_turns_per_day: int | Unset = UNSET
    """ Số lượt ra sân tối đa mỗi ngày, `0` là không giới hạn """
    allow_counter_override: bool | Unset = UNSET
    """ Cho quầy bỏ qua giới hạn lượt """





    def to_dict(self) -> dict[str, Any]:
        auto_select_if_single_source = self.auto_select_if_single_source

        auto_confirm_after_seconds = self.auto_confirm_after_seconds

        quick_pick_tiles: list[str] | None | Unset
        if isinstance(self.quick_pick_tiles, Unset):
            quick_pick_tiles = UNSET
        elif isinstance(self.quick_pick_tiles, list):
            quick_pick_tiles = self.quick_pick_tiles


        else:
            quick_pick_tiles = self.quick_pick_tiles

        max_line_turns_per_day = self.max_line_turns_per_day

        max_teetime_turns_per_day = self.max_teetime_turns_per_day

        allow_counter_override = self.allow_counter_override


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if auto_select_if_single_source is not UNSET:
            field_dict["autoSelectIfSingleSource"] = auto_select_if_single_source
        if auto_confirm_after_seconds is not UNSET:
            field_dict["autoConfirmAfterSeconds"] = auto_confirm_after_seconds
        if quick_pick_tiles is not UNSET:
            field_dict["quickPickTiles"] = quick_pick_tiles
        if max_line_turns_per_day is not UNSET:
            field_dict["maxLineTurnsPerDay"] = max_line_turns_per_day
        if max_teetime_turns_per_day is not UNSET:
            field_dict["maxTeetimeTurnsPerDay"] = max_teetime_turns_per_day
        if allow_counter_override is not UNSET:
            field_dict["allowCounterOverride"] = allow_counter_override

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        auto_select_if_single_source = d.pop("autoSelectIfSingleSource", UNSET)

        auto_confirm_after_seconds = d.pop("autoConfirmAfterSeconds", UNSET)

        def _parse_quick_pick_tiles(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                quick_pick_tiles_type_0 = cast(list[str], data)

                return quick_pick_tiles_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        quick_pick_tiles = _parse_quick_pick_tiles(d.pop("quickPickTiles", UNSET))


        max_line_turns_per_day = d.pop("maxLineTurnsPerDay", UNSET)

        max_teetime_turns_per_day = d.pop("maxTeetimeTurnsPerDay", UNSET)

        allow_counter_override = d.pop("allowCounterOverride", UNSET)

        checkin_config_dto = cls(
            auto_select_if_single_source=auto_select_if_single_source,
            auto_confirm_after_seconds=auto_confirm_after_seconds,
            quick_pick_tiles=quick_pick_tiles,
            max_line_turns_per_day=max_line_turns_per_day,
            max_teetime_turns_per_day=max_teetime_turns_per_day,
            allow_counter_override=allow_counter_override,
        )

        return checkin_config_dto

