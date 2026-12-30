from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="ContractItemDto")



@_attrs_define
class ContractItemDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    product_id: None | Unset | UUID = UNSET
    """ Id sản phẩm """
    description: None | str | Unset = UNSET
    """ Mô tả """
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
    discount_amount: float | Unset = UNSET
    """ Tiền giảm giá, VND """
    line_total: float | Unset = UNSET
    """ Thành tiền, VND """
    is_gift: bool | Unset = UNSET
    """ Là hàng tặng """
    line_note: None | str | Unset = UNSET
    """ Ghi chú của dòng """
    selected_features: list[int] | None | Unset = UNSET
    """ Số thứ tự các tính năng được chọn """
    tax_percent: float | None | Unset = UNSET
    """ Thuế suất, % """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        product_id: None | str | Unset
        if isinstance(self.product_id, Unset):
            product_id = UNSET
        elif isinstance(self.product_id, UUID):
            product_id = str(self.product_id)
        else:
            product_id = self.product_id

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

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

        discount_amount = self.discount_amount

        line_total = self.line_total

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
        })
        if id is not UNSET:
            field_dict["id"] = id
        if product_id is not UNSET:
            field_dict["productId"] = product_id
        if description is not UNSET:
            field_dict["description"] = description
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
        if discount_amount is not UNSET:
            field_dict["discountAmount"] = discount_amount
        if line_total is not UNSET:
            field_dict["lineTotal"] = line_total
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
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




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


        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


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


        discount_amount = d.pop("discountAmount", UNSET)

        line_total = d.pop("lineTotal", UNSET)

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


        contract_item_dto = cls(
            id=id,
            product_id=product_id,
            description=description,
            unit_price=unit_price,
            quantity=quantity,
            unit=unit,
            sku=sku,
            discount_percent=discount_percent,
            discount_amount=discount_amount,
            line_total=line_total,
            is_gift=is_gift,
            line_note=line_note,
            selected_features=selected_features,
            tax_percent=tax_percent,
        )

        return contract_item_dto

