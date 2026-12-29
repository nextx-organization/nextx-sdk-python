from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="BomUsageInput")



@_attrs_define
class BomUsageInput:
    

    min_lot_qty: float | None | Unset = UNSET
    """ Lượng lô tối thiểu """
    max_lot_qty: float | None | Unset = UNSET
    """ Lượng lô tối đa """
    priority: int | Unset = UNSET
    """ Mức ưu tiên """
    when_short_product_id: None | Unset | UUID = UNSET
    when_short_variant_id: None | Unset | UUID = UNSET





    def to_dict(self) -> dict[str, Any]:
        min_lot_qty: float | None | Unset
        if isinstance(self.min_lot_qty, Unset):
            min_lot_qty = UNSET
        else:
            min_lot_qty = self.min_lot_qty

        max_lot_qty: float | None | Unset
        if isinstance(self.max_lot_qty, Unset):
            max_lot_qty = UNSET
        else:
            max_lot_qty = self.max_lot_qty

        priority = self.priority

        when_short_product_id: None | str | Unset
        if isinstance(self.when_short_product_id, Unset):
            when_short_product_id = UNSET
        elif isinstance(self.when_short_product_id, UUID):
            when_short_product_id = str(self.when_short_product_id)
        else:
            when_short_product_id = self.when_short_product_id

        when_short_variant_id: None | str | Unset
        if isinstance(self.when_short_variant_id, Unset):
            when_short_variant_id = UNSET
        elif isinstance(self.when_short_variant_id, UUID):
            when_short_variant_id = str(self.when_short_variant_id)
        else:
            when_short_variant_id = self.when_short_variant_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if min_lot_qty is not UNSET:
            field_dict["minLotQty"] = min_lot_qty
        if max_lot_qty is not UNSET:
            field_dict["maxLotQty"] = max_lot_qty
        if priority is not UNSET:
            field_dict["priority"] = priority
        if when_short_product_id is not UNSET:
            field_dict["whenShortProductId"] = when_short_product_id
        if when_short_variant_id is not UNSET:
            field_dict["whenShortVariantId"] = when_short_variant_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_min_lot_qty(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        min_lot_qty = _parse_min_lot_qty(d.pop("minLotQty", UNSET))


        def _parse_max_lot_qty(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        max_lot_qty = _parse_max_lot_qty(d.pop("maxLotQty", UNSET))


        priority = d.pop("priority", UNSET)

        def _parse_when_short_product_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                when_short_product_id_type_0 = UUID(data)



                return when_short_product_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        when_short_product_id = _parse_when_short_product_id(d.pop("whenShortProductId", UNSET))


        def _parse_when_short_variant_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                when_short_variant_id_type_0 = UUID(data)



                return when_short_variant_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        when_short_variant_id = _parse_when_short_variant_id(d.pop("whenShortVariantId", UNSET))


        bom_usage_input = cls(
            min_lot_qty=min_lot_qty,
            max_lot_qty=max_lot_qty,
            priority=priority,
            when_short_product_id=when_short_product_id,
            when_short_variant_id=when_short_variant_id,
        )

        return bom_usage_input

