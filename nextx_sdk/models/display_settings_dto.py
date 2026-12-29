from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="DisplaySettingsDto")



@_attrs_define
class DisplaySettingsDto:
    

    default_timezone: None | str | Unset = UNSET
    """ Múi giờ mặc định """
    date_format: None | str | Unset = UNSET
    """ Định dạng ngày """
    time_format: None | str | Unset = UNSET
    """ Định dạng giờ """
    number_format: None | str | Unset = UNSET
    """ Định dạng số """
    currency_code: None | str | Unset = UNSET
    """ Mã tiền tệ """
    currency_display: None | str | Unset = UNSET
    """ Cách hiện tiền """
    first_day_of_week: None | str | Unset = UNSET
    """ Ngày đầu tuần """
    rounding_mode: None | str | Unset = UNSET
    """ Cách làm tròn """
    rounding_decimal_places: int | Unset = UNSET
    """ Số chữ số lẻ khi làm tròn """
    quantity_decimal_places: int | Unset = UNSET
    """ Số chữ số lẻ của số lượng """





    def to_dict(self) -> dict[str, Any]:
        default_timezone: None | str | Unset
        if isinstance(self.default_timezone, Unset):
            default_timezone = UNSET
        else:
            default_timezone = self.default_timezone

        date_format: None | str | Unset
        if isinstance(self.date_format, Unset):
            date_format = UNSET
        else:
            date_format = self.date_format

        time_format: None | str | Unset
        if isinstance(self.time_format, Unset):
            time_format = UNSET
        else:
            time_format = self.time_format

        number_format: None | str | Unset
        if isinstance(self.number_format, Unset):
            number_format = UNSET
        else:
            number_format = self.number_format

        currency_code: None | str | Unset
        if isinstance(self.currency_code, Unset):
            currency_code = UNSET
        else:
            currency_code = self.currency_code

        currency_display: None | str | Unset
        if isinstance(self.currency_display, Unset):
            currency_display = UNSET
        else:
            currency_display = self.currency_display

        first_day_of_week: None | str | Unset
        if isinstance(self.first_day_of_week, Unset):
            first_day_of_week = UNSET
        else:
            first_day_of_week = self.first_day_of_week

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
        if default_timezone is not UNSET:
            field_dict["defaultTimezone"] = default_timezone
        if date_format is not UNSET:
            field_dict["dateFormat"] = date_format
        if time_format is not UNSET:
            field_dict["timeFormat"] = time_format
        if number_format is not UNSET:
            field_dict["numberFormat"] = number_format
        if currency_code is not UNSET:
            field_dict["currencyCode"] = currency_code
        if currency_display is not UNSET:
            field_dict["currencyDisplay"] = currency_display
        if first_day_of_week is not UNSET:
            field_dict["firstDayOfWeek"] = first_day_of_week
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
        def _parse_default_timezone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_timezone = _parse_default_timezone(d.pop("defaultTimezone", UNSET))


        def _parse_date_format(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        date_format = _parse_date_format(d.pop("dateFormat", UNSET))


        def _parse_time_format(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        time_format = _parse_time_format(d.pop("timeFormat", UNSET))


        def _parse_number_format(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        number_format = _parse_number_format(d.pop("numberFormat", UNSET))


        def _parse_currency_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency_code = _parse_currency_code(d.pop("currencyCode", UNSET))


        def _parse_currency_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency_display = _parse_currency_display(d.pop("currencyDisplay", UNSET))


        def _parse_first_day_of_week(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        first_day_of_week = _parse_first_day_of_week(d.pop("firstDayOfWeek", UNSET))


        def _parse_rounding_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rounding_mode = _parse_rounding_mode(d.pop("roundingMode", UNSET))


        rounding_decimal_places = d.pop("roundingDecimalPlaces", UNSET)

        quantity_decimal_places = d.pop("quantityDecimalPlaces", UNSET)

        display_settings_dto = cls(
            default_timezone=default_timezone,
            date_format=date_format,
            time_format=time_format,
            number_format=number_format,
            currency_code=currency_code,
            currency_display=currency_display,
            first_day_of_week=first_day_of_week,
            rounding_mode=rounding_mode,
            rounding_decimal_places=rounding_decimal_places,
            quantity_decimal_places=quantity_decimal_places,
        )

        return display_settings_dto

