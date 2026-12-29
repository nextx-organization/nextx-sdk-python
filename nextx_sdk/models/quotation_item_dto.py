from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="QuotationItemDto")



@_attrs_define
class QuotationItemDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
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
    quantity: float | Unset = UNSET
    """ Số lượng """
    discount_type: None | str | Unset = UNSET
    """ Kiểu giảm giá: `PERCENT` theo %, `AMOUNT` theo số tiền """
    discount_value: float | None | Unset = UNSET
    """ Mức giảm, hiểu theo `discountType` """
    line_total: float | Unset = UNSET
    """ Thành tiền, VND """
    is_gift: bool | Unset = UNSET
    """ Là hàng tặng """
    line_note: None | str | Unset = UNSET
    """ Ghi chú của dòng """
    contract_id: None | Unset | UUID = UNSET
    """ Id hợp đồng """
    selected_features: list[int] | None | Unset = UNSET
    """ Số thứ tự các tính năng được chọn """
    tax_percent: float | None | Unset = UNSET
    """ Thuế suất, % """
    section_key: None | str | Unset = UNSET
    """ Mã nhóm dòng mà dòng này thuộc về """
    display_code: None | str | Unset = UNSET
    """ Mã in thay cho mã hàng trên chứng từ """
    display_name: None | str | Unset = UNSET
    """ Tên hiển thị """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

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

        quantity = self.quantity

        discount_type: None | str | Unset
        if isinstance(self.discount_type, Unset):
            discount_type = UNSET
        else:
            discount_type = self.discount_type

        discount_value: float | None | Unset
        if isinstance(self.discount_value, Unset):
            discount_value = UNSET
        else:
            discount_value = self.discount_value

        line_total = self.line_total

        is_gift = self.is_gift

        line_note: None | str | Unset
        if isinstance(self.line_note, Unset):
            line_note = UNSET
        else:
            line_note = self.line_note

        contract_id: None | str | Unset
        if isinstance(self.contract_id, Unset):
            contract_id = UNSET
        elif isinstance(self.contract_id, UUID):
            contract_id = str(self.contract_id)
        else:
            contract_id = self.contract_id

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

        section_key: None | str | Unset
        if isinstance(self.section_key, Unset):
            section_key = UNSET
        else:
            section_key = self.section_key

        display_code: None | str | Unset
        if isinstance(self.display_code, Unset):
            display_code = UNSET
        else:
            display_code = self.display_code

        display_name: None | str | Unset
        if isinstance(self.display_name, Unset):
            display_name = UNSET
        else:
            display_name = self.display_name


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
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
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if discount_type is not UNSET:
            field_dict["discountType"] = discount_type
        if discount_value is not UNSET:
            field_dict["discountValue"] = discount_value
        if line_total is not UNSET:
            field_dict["lineTotal"] = line_total
        if is_gift is not UNSET:
            field_dict["isGift"] = is_gift
        if line_note is not UNSET:
            field_dict["lineNote"] = line_note
        if contract_id is not UNSET:
            field_dict["contractId"] = contract_id
        if selected_features is not UNSET:
            field_dict["selectedFeatures"] = selected_features
        if tax_percent is not UNSET:
            field_dict["taxPercent"] = tax_percent
        if section_key is not UNSET:
            field_dict["sectionKey"] = section_key
        if display_code is not UNSET:
            field_dict["displayCode"] = display_code
        if display_name is not UNSET:
            field_dict["displayName"] = display_name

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

        quantity = d.pop("quantity", UNSET)

        def _parse_discount_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        discount_type = _parse_discount_type(d.pop("discountType", UNSET))


        def _parse_discount_value(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        discount_value = _parse_discount_value(d.pop("discountValue", UNSET))


        line_total = d.pop("lineTotal", UNSET)

        is_gift = d.pop("isGift", UNSET)

        def _parse_line_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        line_note = _parse_line_note(d.pop("lineNote", UNSET))


        def _parse_contract_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                contract_id_type_0 = UUID(data)



                return contract_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        contract_id = _parse_contract_id(d.pop("contractId", UNSET))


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


        def _parse_section_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        section_key = _parse_section_key(d.pop("sectionKey", UNSET))


        def _parse_display_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        display_code = _parse_display_code(d.pop("displayCode", UNSET))


        def _parse_display_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        display_name = _parse_display_name(d.pop("displayName", UNSET))


        quotation_item_dto = cls(
            id=id,
            product_id=product_id,
            product_name=product_name,
            product_sku=product_sku,
            unit_name=unit_name,
            unit_price=unit_price,
            quantity=quantity,
            discount_type=discount_type,
            discount_value=discount_value,
            line_total=line_total,
            is_gift=is_gift,
            line_note=line_note,
            contract_id=contract_id,
            selected_features=selected_features,
            tax_percent=tax_percent,
            section_key=section_key,
            display_code=display_code,
            display_name=display_name,
        )

        return quotation_item_dto

