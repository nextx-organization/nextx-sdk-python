from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="PlanningGroupItem")



@_attrs_define
class PlanningGroupItem:
    

    product_id: UUID | Unset = UNSET
    """ Id sản phẩm """
    variant_id: None | Unset | UUID = UNSET
    """ Id biến thể sản phẩm """
    factor: float | Unset = UNSET
    """ Một đơn vị của mặt hàng bằng bao nhiêu đơn vị của nhóm """
    share_pct: float | None | Unset = UNSET
    """ Tỷ lệ chia số của nhóm cho mặt hàng, %; `null` khi chia theo dự báo """





    def to_dict(self) -> dict[str, Any]:
        product_id: str | Unset = UNSET
        if not isinstance(self.product_id, Unset):
            product_id = str(self.product_id)

        variant_id: None | str | Unset
        if isinstance(self.variant_id, Unset):
            variant_id = UNSET
        elif isinstance(self.variant_id, UUID):
            variant_id = str(self.variant_id)
        else:
            variant_id = self.variant_id

        factor = self.factor

        share_pct: float | None | Unset
        if isinstance(self.share_pct, Unset):
            share_pct = UNSET
        else:
            share_pct = self.share_pct


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if product_id is not UNSET:
            field_dict["productId"] = product_id
        if variant_id is not UNSET:
            field_dict["variantId"] = variant_id
        if factor is not UNSET:
            field_dict["factor"] = factor
        if share_pct is not UNSET:
            field_dict["sharePct"] = share_pct

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _product_id = d.pop("productId", UNSET)
        product_id: UUID | Unset
        if isinstance(_product_id,  Unset):
            product_id = UNSET
        else:
            product_id = UUID(_product_id)




        def _parse_variant_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                variant_id_type_0 = UUID(data)



                return variant_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        variant_id = _parse_variant_id(d.pop("variantId", UNSET))


        factor = d.pop("factor", UNSET)

        def _parse_share_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        share_pct = _parse_share_pct(d.pop("sharePct", UNSET))


        planning_group_item = cls(
            product_id=product_id,
            variant_id=variant_id,
            factor=factor,
            share_pct=share_pct,
        )

        return planning_group_item

