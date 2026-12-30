from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.catalog_variant_dto import CatalogVariantDto





T = TypeVar("T", bound="ProductSearchResultDto")



@_attrs_define
class ProductSearchResultDto:
    

    product_id: UUID | Unset = UNSET
    """ Id sản phẩm """
    product_name: None | str | Unset = UNSET
    """ Tên sản phẩm """
    product_sku: None | str | Unset = UNSET
    """ Mã hàng """
    unit_name: None | str | Unset = UNSET
    """ Tên đơn vị tính """
    unit_price: float | Unset = UNSET
    """ Đơn giá, VND """
    description: None | str | Unset = UNSET
    """ Mô tả """
    variants: list[CatalogVariantDto] | None | Unset = UNSET
    """ Các biến thể """
    match_score: int | Unset = UNSET
    """ Điểm khớp với từ khoá, dùng để xếp thứ tự """





    def to_dict(self) -> dict[str, Any]:
        from ..models.catalog_variant_dto import CatalogVariantDto # noqa: PLC0415
        product_id: str | Unset = UNSET
        if not isinstance(self.product_id, Unset):
            product_id = str(self.product_id)

        product_name: None | str | Unset
        if isinstance(self.product_name, Unset):
            product_name = UNSET
        else:
            product_name = self.product_name

        product_sku: None | str | Unset
        if isinstance(self.product_sku, Unset):
            product_sku = UNSET
        else:
            product_sku = self.product_sku

        unit_name: None | str | Unset
        if isinstance(self.unit_name, Unset):
            unit_name = UNSET
        else:
            unit_name = self.unit_name

        unit_price = self.unit_price

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        variants: list[dict[str, Any]] | None | Unset
        if isinstance(self.variants, Unset):
            variants = UNSET
        elif isinstance(self.variants, list):
            variants = []
            for variants_type_0_item_data in self.variants:
                variants_type_0_item = variants_type_0_item_data.to_dict()
                variants.append(variants_type_0_item)


        else:
            variants = self.variants

        match_score = self.match_score


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if product_id is not UNSET:
            field_dict["productId"] = product_id
        if product_name is not UNSET:
            field_dict["productName"] = product_name
        if product_sku is not UNSET:
            field_dict["productSku"] = product_sku
        if unit_name is not UNSET:
            field_dict["unitName"] = unit_name
        if unit_price is not UNSET:
            field_dict["unitPrice"] = unit_price
        if description is not UNSET:
            field_dict["description"] = description
        if variants is not UNSET:
            field_dict["variants"] = variants
        if match_score is not UNSET:
            field_dict["matchScore"] = match_score

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.catalog_variant_dto import CatalogVariantDto # noqa: PLC0415
        d = dict(src_dict)
        _product_id = d.pop("productId", UNSET)
        product_id: UUID | Unset
        if isinstance(_product_id,  Unset):
            product_id = UNSET
        else:
            product_id = UUID(_product_id)




        def _parse_product_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        product_name = _parse_product_name(d.pop("productName", UNSET))


        def _parse_product_sku(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        product_sku = _parse_product_sku(d.pop("productSku", UNSET))


        def _parse_unit_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit_name = _parse_unit_name(d.pop("unitName", UNSET))


        unit_price = d.pop("unitPrice", UNSET)

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        def _parse_variants(data: object) -> list[CatalogVariantDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                variants_type_0 = []
                _variants_type_0 = data
                for variants_type_0_item_data in (_variants_type_0):
                    variants_type_0_item = CatalogVariantDto.from_dict(variants_type_0_item_data)



                    variants_type_0.append(variants_type_0_item)

                return variants_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CatalogVariantDto] | None | Unset, data)

        variants = _parse_variants(d.pop("variants", UNSET))


        match_score = d.pop("matchScore", UNSET)

        product_search_result_dto = cls(
            product_id=product_id,
            product_name=product_name,
            product_sku=product_sku,
            unit_name=unit_name,
            unit_price=unit_price,
            description=description,
            variants=variants,
            match_score=match_score,
        )

        return product_search_result_dto

