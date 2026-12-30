from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.material_recipe_basis import check_material_recipe_basis
from ..models.material_recipe_basis import MaterialRecipeBasis
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.recipe_lot import RecipeLot





T = TypeVar("T", bound="MaterialRecipe")



@_attrs_define
class MaterialRecipe:
    

    basis: MaterialRecipeBasis | Unset = UNSET
    """ Cách tính định mức: `FIXED` cố định, `PERCENT` theo tỷ lệ, `FILL` bù cho đủ """
    adjust_by: None | str | Unset = UNSET
    standard_value: float | None | Unset = UNSET
    """ Giá trị chuẩn """
    volume_factor: float | Unset = UNSET
    standard_qty: float | Unset = UNSET
    """ Lượng chuẩn """
    standard_bom_qty: float | Unset = UNSET
    """ Lượng định mức chuẩn """
    actual_value: float | None | Unset = UNSET
    """ Giá trị thật, VND """
    lots: list[RecipeLot] | None | Unset = UNSET
    """ Các lô """





    def to_dict(self) -> dict[str, Any]:
        from ..models.recipe_lot import RecipeLot # noqa: PLC0415
        basis: str | Unset = UNSET
        if not isinstance(self.basis, Unset):
            basis = self.basis


        adjust_by: None | str | Unset
        if isinstance(self.adjust_by, Unset):
            adjust_by = UNSET
        else:
            adjust_by = self.adjust_by

        standard_value: float | None | Unset
        if isinstance(self.standard_value, Unset):
            standard_value = UNSET
        else:
            standard_value = self.standard_value

        volume_factor = self.volume_factor

        standard_qty = self.standard_qty

        standard_bom_qty = self.standard_bom_qty

        actual_value: float | None | Unset
        if isinstance(self.actual_value, Unset):
            actual_value = UNSET
        else:
            actual_value = self.actual_value

        lots: list[dict[str, Any]] | None | Unset
        if isinstance(self.lots, Unset):
            lots = UNSET
        elif isinstance(self.lots, list):
            lots = []
            for lots_type_0_item_data in self.lots:
                lots_type_0_item = lots_type_0_item_data.to_dict()
                lots.append(lots_type_0_item)


        else:
            lots = self.lots


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if basis is not UNSET:
            field_dict["basis"] = basis
        if adjust_by is not UNSET:
            field_dict["adjustBy"] = adjust_by
        if standard_value is not UNSET:
            field_dict["standardValue"] = standard_value
        if volume_factor is not UNSET:
            field_dict["volumeFactor"] = volume_factor
        if standard_qty is not UNSET:
            field_dict["standardQty"] = standard_qty
        if standard_bom_qty is not UNSET:
            field_dict["standardBomQty"] = standard_bom_qty
        if actual_value is not UNSET:
            field_dict["actualValue"] = actual_value
        if lots is not UNSET:
            field_dict["lots"] = lots

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.recipe_lot import RecipeLot # noqa: PLC0415
        d = dict(src_dict)
        _basis = d.pop("basis", UNSET)
        basis: MaterialRecipeBasis | Unset
        if isinstance(_basis,  Unset):
            basis = UNSET
        else:
            basis = check_material_recipe_basis(_basis)




        def _parse_adjust_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        adjust_by = _parse_adjust_by(d.pop("adjustBy", UNSET))


        def _parse_standard_value(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        standard_value = _parse_standard_value(d.pop("standardValue", UNSET))


        volume_factor = d.pop("volumeFactor", UNSET)

        standard_qty = d.pop("standardQty", UNSET)

        standard_bom_qty = d.pop("standardBomQty", UNSET)

        def _parse_actual_value(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        actual_value = _parse_actual_value(d.pop("actualValue", UNSET))


        def _parse_lots(data: object) -> list[RecipeLot] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                lots_type_0 = []
                _lots_type_0 = data
                for lots_type_0_item_data in (_lots_type_0):
                    lots_type_0_item = RecipeLot.from_dict(lots_type_0_item_data)



                    lots_type_0.append(lots_type_0_item)

                return lots_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RecipeLot] | None | Unset, data)

        lots = _parse_lots(d.pop("lots", UNSET))


        material_recipe = cls(
            basis=basis,
            adjust_by=adjust_by,
            standard_value=standard_value,
            volume_factor=volume_factor,
            standard_qty=standard_qty,
            standard_bom_qty=standard_bom_qty,
            actual_value=actual_value,
            lots=lots,
        )

        return material_recipe

