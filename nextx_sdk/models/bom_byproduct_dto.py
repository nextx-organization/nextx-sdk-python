from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="BomByproductDto")



@_attrs_define
class BomByproductDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    product_id: UUID | Unset = UNSET
    """ Id sản phẩm """
    qty: float | Unset = UNSET
    """ Số lượng """
    uom: None | str | Unset = UNSET
    """ Đơn vị tính """
    cost_share_pct: float | Unset = UNSET
    """ Tỷ lệ chi phí, % """
    unit_basis: float | None | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        product_id: str | Unset = UNSET
        if not isinstance(self.product_id, Unset):
            product_id = str(self.product_id)

        qty = self.qty

        uom: None | str | Unset
        if isinstance(self.uom, Unset):
            uom = UNSET
        else:
            uom = self.uom

        cost_share_pct = self.cost_share_pct

        unit_basis: float | None | Unset
        if isinstance(self.unit_basis, Unset):
            unit_basis = UNSET
        else:
            unit_basis = self.unit_basis


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if product_id is not UNSET:
            field_dict["productId"] = product_id
        if qty is not UNSET:
            field_dict["qty"] = qty
        if uom is not UNSET:
            field_dict["uom"] = uom
        if cost_share_pct is not UNSET:
            field_dict["costSharePct"] = cost_share_pct
        if unit_basis is not UNSET:
            field_dict["unitBasis"] = unit_basis

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        _product_id = d.pop("productId", UNSET)
        product_id: UUID | Unset
        if isinstance(_product_id,  Unset):
            product_id = UNSET
        else:
            product_id = UUID(_product_id)




        qty = d.pop("qty", UNSET)

        def _parse_uom(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        uom = _parse_uom(d.pop("uom", UNSET))


        cost_share_pct = d.pop("costSharePct", UNSET)

        def _parse_unit_basis(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        unit_basis = _parse_unit_basis(d.pop("unitBasis", UNSET))


        bom_byproduct_dto = cls(
            id=id,
            product_id=product_id,
            qty=qty,
            uom=uom,
            cost_share_pct=cost_share_pct,
            unit_basis=unit_basis,
        )

        return bom_byproduct_dto

