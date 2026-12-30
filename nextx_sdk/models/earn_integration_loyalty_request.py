from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="EarnIntegrationLoyaltyRequest")



@_attrs_define
class EarnIntegrationLoyaltyRequest:
    

    points: int
    """ Số điểm """
    source_event_id: None | str
    """ Id sự kiện bên hệ thống của bạn; dùng để tránh cộng điểm hai lần """
    action_type: None | str | Unset = UNSET
    """ Tên hành động tích điểm; bỏ trống là `MANUAL` """
    note: None | str | Unset = UNSET
    """ Ghi chú """





    def to_dict(self) -> dict[str, Any]:
        points = self.points

        source_event_id: None | str
        source_event_id = self.source_event_id

        action_type: None | str | Unset
        if isinstance(self.action_type, Unset):
            action_type = UNSET
        else:
            action_type = self.action_type

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "points": points,
            "sourceEventId": source_event_id,
        })
        if action_type is not UNSET:
            field_dict["actionType"] = action_type
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        points = d.pop("points")

        def _parse_source_event_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        source_event_id = _parse_source_event_id(d.pop("sourceEventId"))


        def _parse_action_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        action_type = _parse_action_type(d.pop("actionType", UNSET))


        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        earn_integration_loyalty_request = cls(
            points=points,
            source_event_id=source_event_id,
            action_type=action_type,
            note=note,
        )

        return earn_integration_loyalty_request

