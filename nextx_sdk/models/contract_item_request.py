from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="ContractItemRequest")



@_attrs_define
class ContractItemRequest:
    

    description: None | str
    """ Mô tả """
    product_id: None | Unset | UUID = UNSET
    """ Id sản phẩm """
    unit_price: float | Unset = UNSET
    """ Đơn giá, VND """
    quantity: float | Unset = UNSET
    """ Số lượng """
    unit: None | str | Unset = UNSET
    """ Đơn vị tính """
    sku: None | str | Unset = UNSET
    """ Mã hàng """
    discount_percent: float | None | Unset = UNSET
    """ Phần trăm giảm giá """
    is_gift: bool | Unset = UNSET
    """ Là hàng tặng """
    line_note: None | str | Unset = UNSET
    """ Ghi chú của dòng """
    selected_features: list[int] | None | Unset = UNSET
    """ Số thứ tự các tính năng được chọn """
    tax_percent: float | None | Unset = UNSET
    """ Thuế suất, % """





    def to_dict(self) -> dict[str, Any]:
        description: None | str
        description = self.description

        product_id: None | str | Unset
        if isinstance(self.product_id, Unset):
            product_id = UNSET
        elif isinstance(self.product_id, UUID):
            product_id = str(self.product_id)
        else:
            product_id = self.product_id

        unit_price = self.unit_price

        quantity = self.quantity

        unit: None | str | Unset
        if isinstance(self.unit, Unset):
            unit = UNSET
        else:
            unit = self.unit

        sku: None | str | Unset
        if isinstance(self.sku, Unset):
            sku = UNSET
        else:
            sku = self.sku

        discount_percent: float | None | Unset
        if isinstance(self.discount_percent, Unset):
            discount_percent = UNSET
        else:
            discount_percent = self.discount_percent

        is_gift = self.is_gift

        line_note: None | str | Unset
        if isinstance(self.line_note, Unset):
            line_note = UNSET
        else:
            line_note = self.line_note

        selected_features: list[int] | None | Unset
        if isinstance(self.selected_features, Unset):
            selected_features = UNSET
        elif isinstance(self.selected_features, list):
            selected_features = self.selected_features


        else:
            selected_features = self.selected_features

        tax_percent: float | None | Unset
        if isinstance(self.tax_percent, Unset):
            tax_percent = UNSET
        else:
            tax_percent = self.tax_percent


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "description": description,
        })
        if product_id is not UNSET:
            field_dict["productId"] = product_id
        if unit_price is not UNSET:
            field_dict["unitPrice"] = unit_price
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if unit is not UNSET:
            field_dict["unit"] = unit
        if sku is not UNSET:
            field_dict["sku"] = sku
        if discount_percent is not UNSET:
            field_dict["discountPercent"] = discount_percent
        if is_gift is not UNSET:
            field_dict["isGift"] = is_gift
        if line_note is not UNSET:
            field_dict["lineNote"] = line_note
        if selected_features is not UNSET:
            field_dict["selectedFeatures"] = selected_features
        if tax_percent is not UNSET:
            field_dict["taxPercent"] = tax_percent

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))


        def _parse_product_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                product_id_type_0 = UUID(data)



                return product_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        product_id = _parse_product_id(d.pop("productId", UNSET))


        unit_price = d.pop("unitPrice", UNSET)

        quantity = d.pop("quantity", UNSET)

        def _parse_unit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit = _parse_unit(d.pop("unit", UNSET))


        def _parse_sku(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sku = _parse_sku(d.pop("sku", UNSET))


        def _parse_discount_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        discount_percent = _parse_discount_percent(d.pop("discountPercent", UNSET))


        is_gift = d.pop("isGift", UNSET)

        def _parse_line_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        line_note = _parse_line_note(d.pop("lineNote", UNSET))


        def _parse_selected_features(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                selected_features_type_0 = cast(list[int], data)

                return selected_features_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        selected_features = _parse_selected_features(d.pop("selectedFeatures", UNSET))


        def _parse_tax_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        tax_percent = _parse_tax_percent(d.pop("taxPercent", UNSET))


        contract_item_request = cls(
            description=description,
            product_id=product_id,
            unit_price=unit_price,
            quantity=quantity,
            unit=unit,
            sku=sku,
            discount_percent=discount_percent,
            is_gift=is_gift,
            line_note=line_note,
            selected_features=selected_features,
            tax_percent=tax_percent,
        )

        return contract_item_request

