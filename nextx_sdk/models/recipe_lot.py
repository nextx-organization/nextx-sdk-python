from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="RecipeLot")



@_attrs_define
class RecipeLot:
    

    lot_no: None | str | Unset = UNSET
    """ Số lô """
    value: float | None | Unset = UNSET
    """ Giá trị """
    qty: float | Unset = UNSET
    """ Số lượng """





    def to_dict(self) -> dict[str, Any]:
        lot_no: None | str | Unset
        if isinstance(self.lot_no, Unset):
            lot_no = UNSET
        else:
            lot_no = self.lot_no

        value: float | None | Unset
        if isinstance(self.value, Unset):
            value = UNSET
        else:
            value = self.value

        qty = self.qty


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if lot_no is not UNSET:
            field_dict["lotNo"] = lot_no
        if value is not UNSET:
            field_dict["value"] = value
        if qty is not UNSET:
            field_dict["qty"] = qty

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_lot_no(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lot_no = _parse_lot_no(d.pop("lotNo", UNSET))


        def _parse_value(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        value = _parse_value(d.pop("value", UNSET))


        qty = d.pop("qty", UNSET)

        recipe_lot = cls(
            lot_no=lot_no,
            value=value,
            qty=qty,
        )

        return recipe_lot

