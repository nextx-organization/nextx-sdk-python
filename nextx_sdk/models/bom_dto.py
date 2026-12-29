from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.bom_dto_cost_split import BomDtoCostSplit
from ..models.bom_dto_cost_split import check_bom_dto_cost_split
from ..models.bom_dto_status import BomDtoStatus
from ..models.bom_dto_status import check_bom_dto_status
from ..models.bom_dto_type import BomDtoType
from ..models.bom_dto_type import check_bom_dto_type
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.bom_byproduct_dto import BomByproductDto
  from ..models.bom_line_dto import BomLineDto
  from ..models.bom_note import BomNote
  from ..models.bom_usage_input import BomUsageInput
  from ..models.recipe_phase import RecipePhase





T = TypeVar("T", bound="BomDto")



@_attrs_define
class BomDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    code: None | str | Unset = UNSET
    """ Mã """
    name: None | str | Unset = UNSET
    """ Tên """
    product_id: UUID | Unset = UNSET
    """ Id sản phẩm """
    variant_id: None | Unset | UUID = UNSET
    """ Id biến thể sản phẩm """
    version: int | Unset = UNSET
    """ Phiên bản """
    status: BomDtoStatus | Unset = UNSET
    """ Trạng thái """
    type_: BomDtoType | Unset = UNSET
    """ Loại """
    effective_from: datetime.date | Unset = UNSET
    """ Hiệu lực từ """
    effective_to: datetime.date | None | Unset = UNSET
    """ Hiệu lực đến """
    base_qty: float | Unset = UNSET
    """ Số lượng gốc của định mức """
    uom: None | str | Unset = UNSET
    """ Đơn vị tính """
    routing_id: None | Unset | UUID = UNSET
    """ Id quy trình công đoạn """
    note: None | str | Unset = UNSET
    """ Ghi chú """
    lines: list[BomLineDto] | None | Unset = UNSET
    """ Các dòng """
    byproducts: list[BomByproductDto] | None | Unset = UNSET
    """ Các sản phẩm phụ """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    updated_at: datetime.datetime | Unset = UNSET
    """ Thời điểm cập nhật gần nhất """
    cost_split: BomDtoCostSplit | Unset = UNSET
    """ Cách chia chi phí """
    cost_split_basis: float | None | Unset = UNSET
    is_recipe: bool | Unset = UNSET
    """ Là công thức mẻ """
    min_batch_qty: float | None | Unset = UNSET
    """ Lượng mẻ tối thiểu """
    max_batch_qty: float | None | Unset = UNSET
    """ Lượng mẻ tối đa """
    phases: list[RecipePhase] | None | Unset = UNSET
    """ Các giai đoạn """
    alternative: None | str | Unset = UNSET
    """ Phương án """
    usage: BomUsageInput | Unset = UNSET
    notes: list[BomNote] | None | Unset = UNSET
    """ Ghi chú """





    def to_dict(self) -> dict[str, Any]:
        from ..models.bom_byproduct_dto import BomByproductDto # noqa: PLC0415
        from ..models.bom_line_dto import BomLineDto # noqa: PLC0415
        from ..models.bom_note import BomNote # noqa: PLC0415
        from ..models.bom_usage_input import BomUsageInput # noqa: PLC0415
        from ..models.recipe_phase import RecipePhase # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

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

        version = self.version

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_


        effective_from: str | Unset = UNSET
        if not isinstance(self.effective_from, Unset):
            effective_from = self.effective_from.isoformat()

        effective_to: None | str | Unset
        if isinstance(self.effective_to, Unset):
            effective_to = UNSET
        elif isinstance(self.effective_to, datetime.date):
            effective_to = self.effective_to.isoformat()
        else:
            effective_to = self.effective_to

        base_qty = self.base_qty

        uom: None | str | Unset
        if isinstance(self.uom, Unset):
            uom = UNSET
        else:
            uom = self.uom

        routing_id: None | str | Unset
        if isinstance(self.routing_id, Unset):
            routing_id = UNSET
        elif isinstance(self.routing_id, UUID):
            routing_id = str(self.routing_id)
        else:
            routing_id = self.routing_id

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

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        cost_split: str | Unset = UNSET
        if not isinstance(self.cost_split, Unset):
            cost_split = self.cost_split


        cost_split_basis: float | None | Unset
        if isinstance(self.cost_split_basis, Unset):
            cost_split_basis = UNSET
        else:
            cost_split_basis = self.cost_split_basis

        is_recipe = self.is_recipe

        min_batch_qty: float | None | Unset
        if isinstance(self.min_batch_qty, Unset):
            min_batch_qty = UNSET
        else:
            min_batch_qty = self.min_batch_qty

        max_batch_qty: float | None | Unset
        if isinstance(self.max_batch_qty, Unset):
            max_batch_qty = UNSET
        else:
            max_batch_qty = self.max_batch_qty

        phases: list[dict[str, Any]] | None | Unset
        if isinstance(self.phases, Unset):
            phases = UNSET
        elif isinstance(self.phases, list):
            phases = []
            for phases_type_0_item_data in self.phases:
                phases_type_0_item = phases_type_0_item_data.to_dict()
                phases.append(phases_type_0_item)


        else:
            phases = self.phases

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
        })
        if id is not UNSET:
            field_dict["id"] = id
        if code is not UNSET:
            field_dict["code"] = code
        if name is not UNSET:
            field_dict["name"] = name
        if product_id is not UNSET:
            field_dict["productId"] = product_id
        if variant_id is not UNSET:
            field_dict["variantId"] = variant_id
        if version is not UNSET:
            field_dict["version"] = version
        if status is not UNSET:
            field_dict["status"] = status
        if type_ is not UNSET:
            field_dict["type"] = type_
        if effective_from is not UNSET:
            field_dict["effectiveFrom"] = effective_from
        if effective_to is not UNSET:
            field_dict["effectiveTo"] = effective_to
        if base_qty is not UNSET:
            field_dict["baseQty"] = base_qty
        if uom is not UNSET:
            field_dict["uom"] = uom
        if routing_id is not UNSET:
            field_dict["routingId"] = routing_id
        if note is not UNSET:
            field_dict["note"] = note
        if lines is not UNSET:
            field_dict["lines"] = lines
        if byproducts is not UNSET:
            field_dict["byproducts"] = byproducts
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if cost_split is not UNSET:
            field_dict["costSplit"] = cost_split
        if cost_split_basis is not UNSET:
            field_dict["costSplitBasis"] = cost_split_basis
        if is_recipe is not UNSET:
            field_dict["isRecipe"] = is_recipe
        if min_batch_qty is not UNSET:
            field_dict["minBatchQty"] = min_batch_qty
        if max_batch_qty is not UNSET:
            field_dict["maxBatchQty"] = max_batch_qty
        if phases is not UNSET:
            field_dict["phases"] = phases
        if alternative is not UNSET:
            field_dict["alternative"] = alternative
        if usage is not UNSET:
            field_dict["usage"] = usage
        if notes is not UNSET:
            field_dict["notes"] = notes

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.bom_byproduct_dto import BomByproductDto # noqa: PLC0415
        from ..models.bom_line_dto import BomLineDto # noqa: PLC0415
        from ..models.bom_note import BomNote # noqa: PLC0415
        from ..models.bom_usage_input import BomUsageInput # noqa: PLC0415
        from ..models.recipe_phase import RecipePhase # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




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


        version = d.pop("version", UNSET)

        _status = d.pop("status", UNSET)
        status: BomDtoStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_bom_dto_status(_status)




        _type_ = d.pop("type", UNSET)
        type_: BomDtoType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = check_bom_dto_type(_type_)




        _effective_from = d.pop("effectiveFrom", UNSET)
        effective_from: datetime.date | Unset
        if isinstance(_effective_from,  Unset):
            effective_from = UNSET
        else:
            effective_from = datetime.date.fromisoformat(_effective_from)




        def _parse_effective_to(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                effective_to_type_0 = datetime.date.fromisoformat(data)



                return effective_to_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        effective_to = _parse_effective_to(d.pop("effectiveTo", UNSET))


        base_qty = d.pop("baseQty", UNSET)

        def _parse_uom(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        uom = _parse_uom(d.pop("uom", UNSET))


        def _parse_routing_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                routing_id_type_0 = UUID(data)



                return routing_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        routing_id = _parse_routing_id(d.pop("routingId", UNSET))


        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        def _parse_lines(data: object) -> list[BomLineDto] | None | Unset:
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
                    lines_type_0_item = BomLineDto.from_dict(lines_type_0_item_data)



                    lines_type_0.append(lines_type_0_item)

                return lines_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[BomLineDto] | None | Unset, data)

        lines = _parse_lines(d.pop("lines", UNSET))


        def _parse_byproducts(data: object) -> list[BomByproductDto] | None | Unset:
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
                    byproducts_type_0_item = BomByproductDto.from_dict(byproducts_type_0_item_data)



                    byproducts_type_0.append(byproducts_type_0_item)

                return byproducts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[BomByproductDto] | None | Unset, data)

        byproducts = _parse_byproducts(d.pop("byproducts", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        _updated_at = d.pop("updatedAt", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at,  Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)




        _cost_split = d.pop("costSplit", UNSET)
        cost_split: BomDtoCostSplit | Unset
        if isinstance(_cost_split,  Unset):
            cost_split = UNSET
        else:
            cost_split = check_bom_dto_cost_split(_cost_split)




        def _parse_cost_split_basis(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        cost_split_basis = _parse_cost_split_basis(d.pop("costSplitBasis", UNSET))


        is_recipe = d.pop("isRecipe", UNSET)

        def _parse_min_batch_qty(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        min_batch_qty = _parse_min_batch_qty(d.pop("minBatchQty", UNSET))


        def _parse_max_batch_qty(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        max_batch_qty = _parse_max_batch_qty(d.pop("maxBatchQty", UNSET))


        def _parse_phases(data: object) -> list[RecipePhase] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                phases_type_0 = []
                _phases_type_0 = data
                for phases_type_0_item_data in (_phases_type_0):
                    phases_type_0_item = RecipePhase.from_dict(phases_type_0_item_data)



                    phases_type_0.append(phases_type_0_item)

                return phases_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RecipePhase] | None | Unset, data)

        phases = _parse_phases(d.pop("phases", UNSET))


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


        bom_dto = cls(
            id=id,
            code=code,
            name=name,
            product_id=product_id,
            variant_id=variant_id,
            version=version,
            status=status,
            type_=type_,
            effective_from=effective_from,
            effective_to=effective_to,
            base_qty=base_qty,
            uom=uom,
            routing_id=routing_id,
            note=note,
            lines=lines,
            byproducts=byproducts,
            created_at=created_at,
            updated_at=updated_at,
            cost_split=cost_split,
            cost_split_basis=cost_split_basis,
            is_recipe=is_recipe,
            min_batch_qty=min_batch_qty,
            max_batch_qty=max_batch_qty,
            phases=phases,
            alternative=alternative,
            usage=usage,
            notes=notes,
        )

        return bom_dto

