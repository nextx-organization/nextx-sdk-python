from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="SettingsDisplaySettingsDto")



@_attrs_define
class SettingsDisplaySettingsDto:
    

    currency_code: None | str | Unset = UNSET
    """ Mã tiền tệ """
    number_format: None | str | Unset = UNSET
    """ Định dạng số """
    rounding_mode: None | str | Unset = UNSET
    """ Cách làm tròn """
    rounding_decimal_places: int | Unset = UNSET
    """ Số chữ số lẻ khi làm tròn """
    quantity_decimal_places: int | Unset = UNSET
    """ Số chữ số lẻ của số lượng """





    def to_dict(self) -> dict[str, Any]:
        currency_code: None | str | Unset
        if isinstance(self.currency_code, Unset):
            currency_code = UNSET
        else:
            currency_code = self.currency_code

        number_format: None | str | Unset
        if isinstance(self.number_format, Unset):
            number_format = UNSET
        else:
            number_format = self.number_format

        rounding_mode: None | str | Unset
        if isinstance(self.rounding_mode, Unset):
            rounding_mode = UNSET
        else:
            rounding_mode = self.rounding_mode

        rounding_decimal_places = self.rounding_decimal_places

        quantity_decimal_places = self.quantity_decimal_places


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if currency_code is not UNSET:
            field_dict["currencyCode"] = currency_code
        if number_format is not UNSET:
            field_dict["numberFormat"] = number_format
        if rounding_mode is not UNSET:
            field_dict["roundingMode"] = rounding_mode
        if rounding_decimal_places is not UNSET:
            field_dict["roundingDecimalPlaces"] = rounding_decimal_places
        if quantity_decimal_places is not UNSET:
            field_dict["quantityDecimalPlaces"] = quantity_decimal_places

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_currency_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency_code = _parse_currency_code(d.pop("currencyCode", UNSET))


        def _parse_number_format(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        number_format = _parse_number_format(d.pop("numberFormat", UNSET))


        def _parse_rounding_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rounding_mode = _parse_rounding_mode(d.pop("roundingMode", UNSET))


        rounding_decimal_places = d.pop("roundingDecimalPlaces", UNSET)

        quantity_decimal_places = d.pop("quantityDecimalPlaces", UNSET)

        settings_display_settings_dto = cls(
            currency_code=currency_code,
            number_format=number_format,
            rounding_mode=rounding_mode,
            rounding_decimal_places=rounding_decimal_places,
            quantity_decimal_places=quantity_decimal_places,
        )

        return settings_display_settings_dto

