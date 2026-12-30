from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="JournalLineFx")



@_attrs_define
class JournalLineFx:
    

    currency_code: None | str | Unset = UNSET
    """ Mã tiền tệ """
    fx_rate: float | Unset = UNSET
    """ Tỷ giá """
    amount_fx: float | Unset = UNSET
    """ Số tiền ngoại tệ """





    def to_dict(self) -> dict[str, Any]:
        currency_code: None | str | Unset
        if isinstance(self.currency_code, Unset):
            currency_code = UNSET
        else:
            currency_code = self.currency_code

        fx_rate = self.fx_rate

        amount_fx = self.amount_fx


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if currency_code is not UNSET:
            field_dict["currencyCode"] = currency_code
        if fx_rate is not UNSET:
            field_dict["fxRate"] = fx_rate
        if amount_fx is not UNSET:
            field_dict["amountFx"] = amount_fx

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


        fx_rate = d.pop("fxRate", UNSET)

        amount_fx = d.pop("amountFx", UNSET)

        journal_line_fx = cls(
            currency_code=currency_code,
            fx_rate=fx_rate,
            amount_fx=amount_fx,
        )

        return journal_line_fx

