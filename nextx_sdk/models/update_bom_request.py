from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_bom_request_cost_split import check_update_bom_request_cost_split
from ..models.update_bom_request_cost_split import UpdateBomRequestCostSplit
from ..models.update_bom_request_type import check_update_bom_request_type
from ..models.update_bom_request_type import UpdateBomRequestType
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.bom_byproduct_input import BomByproductInput
  from ..models.bom_line_input import BomLineInput
  from ..models.bom_note import BomNote
  from ..models.bom_usage_input import BomUsageInput
  from ..models.recipe_input import RecipeInput





T = TypeVar("T", bound="UpdateBomRequest")



@_attrs_define
class UpdateBomRequest:
    

    base_qty: float
    """ Số lượng gốc của định mức """
    uom: None | str
    """ Đơn vị tính """
    name: None | str | Unset = UNSET
    """ Tên """
    type_: UpdateBomRequestType | Unset = UNSET
    """ Loại """
    effective_from: datetime.date | Unset = UNSET
    """ Hiệu lực từ """
    note: None | str | Unset = UNSET
    """ Ghi chú """
    lines: list[BomLineInput] | None | Unset = UNSET
    """ Các dòng """
    byproducts: list[BomByproductInput] | None | Unset = UNSET
    """ Các sản phẩm phụ """
    cost_split: UpdateBomRequestCostSplit | Unset = UNSET
    """ Cách chia chi phí """
    cost_split_basis: float | None | Unset = UNSET
    """ Cơ sở chia chi phí của một đơn vị sản phẩm chính """
    recipe: RecipeInput | Unset = UNSET
    usage: BomUsageInput | Unset = UNSET
    notes: list[BomNote] | None | Unset = UNSET
    """ Ghi chú """





    def to_dict(self) -> dict[str, Any]:
        from ..models.bom_byproduct_input import BomByproductInput # noqa: PLC0415
        from ..models.bom_line_input import BomLineInput # noqa: PLC0415
        from ..models.bom_note import BomNote # noqa: PLC0415
        from ..models.bom_usage_input import BomUsageInput # noqa: PLC0415
        from ..models.recipe_input import RecipeInput # noqa: PLC0415
        base_qty = self.base_qty

        uom: None | str
        uom = self.uom

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_


        effective_from: str | Unset = UNSET
        if not isinstance(self.effective_from, Unset):
            effective_from = self.effective_from.isoformat()

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        lines: list[dict[str, Any]] | None | Unset
        if isinstance(self.lines, Unset):
            lines = UNSET
        elif isinstance(self.lines, list):
            lines = []
            for lines_type_0_item_data in self.lines:
                lines_type_0_item = lines_type_0_item_data.to_dict()
                lines.append(lines_type_0_item)


        else:
            lines = self.lines

        byproducts: list[dict[str, Any]] | None | Unset
        if isinstance(self.byproducts, Unset):
            byproducts = UNSET
        elif isinstance(self.byproducts, list):
            byproducts = []
            for byproducts_type_0_item_data in self.byproducts:
                byproducts_type_0_item = byproducts_type_0_item_data.to_dict()
                byproducts.append(byproducts_type_0_item)


        else:
            byproducts = self.byproducts

        cost_split: str | Unset = UNSET
        if not isinstance(self.cost_split, Unset):
            cost_split = self.cost_split


        cost_split_basis: float | None | Unset
        if isinstance(self.cost_split_basis, Unset):
            cost_split_basis = UNSET
        else:
            cost_split_basis = self.cost_split_basis

        recipe: dict[str, Any] | Unset = UNSET
        if not isinstance(self.recipe, Unset):
            recipe = self.recipe.to_dict()

        usage: dict[str, Any] | Unset = UNSET
        if not isinstance(self.usage, Unset):
            usage = self.usage.to_dict()

        notes: list[dict[str, Any]] | None | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        elif isinstance(self.notes, list):
            notes = []
            for notes_type_0_item_data in self.notes:
                notes_type_0_item = notes_type_0_item_data.to_dict()
                notes.append(notes_type_0_item)


        else:
            notes = self.notes


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "baseQty": base_qty,
            "uom": uom,
        })
        if name is not UNSET:
            field_dict["name"] = name
        if type_ is not UNSET:
            field_dict["type"] = type_
        if effective_from is not UNSET:
            field_dict["effectiveFrom"] = effective_from
        if note is not UNSET:
            field_dict["note"] = note
        if lines is not UNSET:
            field_dict["lines"] = lines
        if byproducts is not UNSET:
            field_dict["byproducts"] = byproducts
        if cost_split is not UNSET:
            field_dict["costSplit"] = cost_split
        if cost_split_basis is not UNSET:
            field_dict["costSplitBasis"] = cost_split_basis
        if recipe is not UNSET:
            field_dict["recipe"] = recipe
        if usage is not UNSET:
            field_dict["usage"] = usage
        if notes is not UNSET:
            field_dict["notes"] = notes

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.bom_byproduct_input import BomByproductInput # noqa: PLC0415
        from ..models.bom_line_input import BomLineInput # noqa: PLC0415
        from ..models.bom_note import BomNote # noqa: PLC0415
        from ..models.bom_usage_input import BomUsageInput # noqa: PLC0415
        from ..models.recipe_input import RecipeInput # noqa: PLC0415
        d = dict(src_dict)
        base_qty = d.pop("baseQty")

        def _parse_uom(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        uom = _parse_uom(d.pop("uom"))


        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        _type_ = d.pop("type", UNSET)
        type_: UpdateBomRequestType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = check_update_bom_request_type(_type_)




        _effective_from = d.pop("effectiveFrom", UNSET)
        effective_from: datetime.date | Unset
        if isinstance(_effective_from,  Unset):
            effective_from = UNSET
        else:
            effective_from = datetime.date.fromisoformat(_effective_from)




        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        def _parse_lines(data: object) -> list[BomLineInput] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                lines_type_0 = []
                _lines_type_0 = data
                for lines_type_0_item_data in (_lines_type_0):
                    lines_type_0_item = BomLineInput.from_dict(lines_type_0_item_data)



                    lines_type_0.append(lines_type_0_item)

                return lines_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[BomLineInput] | None | Unset, data)

        lines = _parse_lines(d.pop("lines", UNSET))


        def _parse_byproducts(data: object) -> list[BomByproductInput] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                byproducts_type_0 = []
                _byproducts_type_0 = data
                for byproducts_type_0_item_data in (_byproducts_type_0):
                    byproducts_type_0_item = BomByproductInput.from_dict(byproducts_type_0_item_data)



                    byproducts_type_0.append(byproducts_type_0_item)

                return byproducts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[BomByproductInput] | None | Unset, data)

        byproducts = _parse_byproducts(d.pop("byproducts", UNSET))


        _cost_split = d.pop("costSplit", UNSET)
        cost_split: UpdateBomRequestCostSplit | Unset
        if isinstance(_cost_split,  Unset):
            cost_split = UNSET
        else:
            cost_split = check_update_bom_request_cost_split(_cost_split)




        def _parse_cost_split_basis(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        cost_split_basis = _parse_cost_split_basis(d.pop("costSplitBasis", UNSET))


        _recipe = d.pop("recipe", UNSET)
        recipe: RecipeInput | Unset
        if isinstance(_recipe,  Unset):
            recipe = UNSET
        else:
            recipe = RecipeInput.from_dict(_recipe)




        _usage = d.pop("usage", UNSET)
        usage: BomUsageInput | Unset
        if isinstance(_usage,  Unset):
            usage = UNSET
        else:
            usage = BomUsageInput.from_dict(_usage)




        def _parse_notes(data: object) -> list[BomNote] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                notes_type_0 = []
                _notes_type_0 = data
                for notes_type_0_item_data in (_notes_type_0):
                    notes_type_0_item = BomNote.from_dict(notes_type_0_item_data)



                    notes_type_0.append(notes_type_0_item)

                return notes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[BomNote] | None | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        update_bom_request = cls(
            base_qty=base_qty,
            uom=uom,
            name=name,
            type_=type_,
            effective_from=effective_from,
            note=note,
            lines=lines,
            byproducts=byproducts,
            cost_split=cost_split,
            cost_split_basis=cost_split_basis,
            recipe=recipe,
            usage=usage,
            notes=notes,
        )

        return update_bom_request

