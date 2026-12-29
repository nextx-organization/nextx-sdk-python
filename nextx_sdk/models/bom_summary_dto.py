from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.bom_summary_dto_status import BomSummaryDtoStatus
from ..models.bom_summary_dto_status import check_bom_summary_dto_status
from ..models.bom_summary_dto_type import BomSummaryDtoType
from ..models.bom_summary_dto_type import check_bom_summary_dto_type
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.bom_usage_input import BomUsageInput





T = TypeVar("T", bound="BomSummaryDto")



@_attrs_define
class BomSummaryDto:
    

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
    status: BomSummaryDtoStatus | Unset = UNSET
    """ Trạng thái """
    type_: BomSummaryDtoType | Unset = UNSET
    """ Loại """
    effective_from: datetime.date | Unset = UNSET
    """ Hiệu lực từ """
    effective_to: datetime.date | None | Unset = UNSET
    """ Hiệu lực đến """
    base_qty: float | Unset = UNSET
    """ Số lượng gốc của định mức """
    uom: None | str | Unset = UNSET
    """ Đơn vị tính """
    line_count: int | Unset = UNSET
    """ Số dòng """
    updated_at: datetime.datetime | Unset = UNSET
    """ Thời điểm cập nhật gần nhất """
    is_recipe: bool | Unset = UNSET
    """ Là công thức mẻ """
    alternative: None | str | Unset = UNSET
    """ Phương án """
    usage: BomUsageInput | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.bom_usage_input import BomUsageInput # noqa: PLC0415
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

        line_count = self.line_count

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        is_recipe = self.is_recipe

        alternative: None | str | Unset
        if isinstance(self.alternative, Unset):
            alternative = UNSET
        else:
            alternative = self.alternative

        usage: dict[str, Any] | Unset = UNSET
        if not isinstance(self.usage, Unset):
            usage = self.usage.to_dict()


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
        if line_count is not UNSET:
            field_dict["lineCount"] = line_count
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if is_recipe is not UNSET:
            field_dict["isRecipe"] = is_recipe
        if alternative is not UNSET:
            field_dict["alternative"] = alternative
        if usage is not UNSET:
            field_dict["usage"] = usage

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.bom_usage_input import BomUsageInput # noqa: PLC0415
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
        status: BomSummaryDtoStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_bom_summary_dto_status(_status)




        _type_ = d.pop("type", UNSET)
        type_: BomSummaryDtoType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = check_bom_summary_dto_type(_type_)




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


        line_count = d.pop("lineCount", UNSET)

        _updated_at = d.pop("updatedAt", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at,  Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)




        is_recipe = d.pop("isRecipe", UNSET)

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




        bom_summary_dto = cls(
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
            line_count=line_count,
            updated_at=updated_at,
            is_recipe=is_recipe,
            alternative=alternative,
            usage=usage,
        )

        return bom_summary_dto

