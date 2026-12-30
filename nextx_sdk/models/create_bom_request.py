from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_bom_request_cost_split import check_create_bom_request_cost_split
from ..models.create_bom_request_cost_split import CreateBomRequestCostSplit
from ..models.create_bom_request_type import check_create_bom_request_type
from ..models.create_bom_request_type import CreateBomRequestType
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.bom_byproduct_input import BomByproductInput
  from ..models.bom_line_input import BomLineInput
  from ..models.bom_note import BomNote
  from ..models.bom_usage_input import BomUsageInput
  from ..models.recipe_input import RecipeInput





T = TypeVar("T", bound="CreateBomRequest")



@_attrs_define
class CreateBomRequest:
    

    product_id: UUID
    """ Id sản phẩm """
    base_qty: float
    """ Số lượng gốc của định mức """
    uom: None | str
    """ Đơn vị tính """
    variant_id: None | Unset | UUID = UNSET
    """ Id biến thể sản phẩm """
    code: None | str | Unset = UNSET
    """ Mã """
    name: None | str | Unset = UNSET
    """ Tên """
    type_: CreateBomRequestType | Unset = UNSET
    """ Loại """
    effective_from: datetime.date | None | Unset = UNSET
    """ Hiệu lực từ """
    note: None | str | Unset = UNSET
    """ Ghi chú """
    lines: list[BomLineInput] | None | Unset = UNSET
    """ Các dòng """
    byproducts: list[BomByproductInput] | None | Unset = UNSET
    """ Các sản phẩm phụ """
    cost_split: CreateBomRequestCostSplit | Unset = UNSET
    """ Cách chia chi phí """
    cost_split_basis: float | None | Unset = UNSET
    """ Cơ sở chia chi phí của một đơn vị sản phẩm chính """
    recipe: RecipeInput | Unset = UNSET
    alternative: None | str | Unset = UNSET
    """ Phương án """
    usage: BomUsageInput | Unset = UNSET
    notes: list[BomNote] | None | Unset = UNSET
    """ Ghi chú """





    def to_dict(self) -> dict[str, Any]:
        from ..models.bom_byproduct_input import BomByproductInput # noqa: PLC0415
        from ..models.bom_line_input import BomLineInput # noqa: PLC0415
        from ..models.bom_note import BomNote # noqa: PLC0415
        from ..models.bom_usage_input import BomUsageInput # noqa: PLC0415
        from ..models.recipe_input import RecipeInput # noqa: PLC0415
        product_id = str(self.product_id)

        base_qty = self.base_qty

        uom: None | str
        uom = self.uom

        variant_id: None | str | Unset
        if isinstance(self.variant_id, Unset):
            variant_id = UNSET
        elif isinstance(self.variant_id, UUID):
            variant_id = str(self.variant_id)
        else:
            variant_id = self.variant_id

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_


        effective_from: None | str | Unset
        if isinstance(self.effective_from, Unset):
            effective_from = UNSET
        elif isinstance(self.effective_from, datetime.date):
            effective_from = self.effective_from.isoformat()
        else:
            effective_from = self.effective_from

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

        alternative: None | str | Unset
        if isinstance(self.alternative, Unset):
            alternative = UNSET
        else:
            alternative = self.alternative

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
            "productId": product_id,
            "baseQty": base_qty,
            "uom": uom,
        })
        if variant_id is not UNSET:
            field_dict["variantId"] = variant_id
        if code is not UNSET:
            field_dict["code"] = code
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
        if alternative is not UNSET:
            field_dict["alternative"] = alternative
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
        product_id = UUID(d.pop("productId"))




        base_qty = d.pop("baseQty")

        def _parse_uom(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        uom = _parse_uom(d.pop("uom"))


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


        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        _type_ = d.pop("type", UNSET)
        type_: CreateBomRequestType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = check_create_bom_request_type(_type_)




        def _parse_effective_from(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                effective_from_type_0 = datetime.date.fromisoformat(data)



                return effective_from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        effective_from = _parse_effective_from(d.pop("effectiveFrom", UNSET))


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
        cost_split: CreateBomRequestCostSplit | Unset
        if isinstance(_cost_split,  Unset):
            cost_split = UNSET
        else:
            cost_split = check_create_bom_request_cost_split(_cost_split)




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




        def _parse_alternative(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        alternative = _parse_alternative(d.pop("alternative", UNSET))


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


        create_bom_request = cls(
            product_id=product_id,
            base_qty=base_qty,
            uom=uom,
            variant_id=variant_id,
            code=code,
            name=name,
            type_=type_,
            effective_from=effective_from,
            note=note,
            lines=lines,
            byproducts=byproducts,
            cost_split=cost_split,
            cost_split_basis=cost_split_basis,
            recipe=recipe,
            alternative=alternative,
            usage=usage,
            notes=notes,
        )

        return create_bom_request

