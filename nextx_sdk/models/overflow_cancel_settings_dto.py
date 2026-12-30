from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="OverflowCancelSettingsDto")



@_attrs_define
class OverflowCancelSettingsDto:
    

    request_cancel_allowed: bool
    booking_cancel_block: None | str





    def to_dict(self) -> dict[str, Any]:
        request_cancel_allowed = self.request_cancel_allowed

        booking_cancel_block: None | str
        booking_cancel_block = self.booking_cancel_block


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "requestCancelAllowed": request_cancel_allowed,
            "bookingCancelBlock": booking_cancel_block,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        request_cancel_allowed = d.pop("requestCancelAllowed")

        def _parse_booking_cancel_block(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        booking_cancel_block = _parse_booking_cancel_block(d.pop("bookingCancelBlock"))


        overflow_cancel_settings_dto = cls(
            request_cancel_allowed=request_cancel_allowed,
            booking_cancel_block=booking_cancel_block,
        )

        return overflow_cancel_settings_dto

