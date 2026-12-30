from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="ProShopOrderItemDto")



@_attrs_define
class ProShopOrderItemDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    kind: None | str | Unset = UNSET
    """ Loại dòng: `PRODUCT` sản phẩm, `SERVICE` dịch vụ """
    product_id: None | Unset | UUID = UNSET
    """ Id sản phẩm """
    variant_id: None | Unset | UUID = UNSET
    """ Id biến thể sản phẩm """
    addon_id: None | Unset | UUID = UNSET
    """ Id dịch vụ thêm """
    sku: None | str | Unset = UNSET
    """ Mã hàng """
    name: None | str | Unset = UNSET
    """ Tên """
    unit_code: None | str | Unset = UNSET
    """ Mã đơn vị tính """
    quantity: int | Unset = UNSET
    """ Số lượng """
    unit_price: float | Unset = UNSET
    """ Đơn giá, VND """
    vat_percent: float | Unset = UNSET
    """ Thuế suất GTGT, % """
    discount_amount: int | Unset = UNSET
    """ Tiền giảm giá, VND """
    line_total: int | Unset = UNSET
    """ Thành tiền, VND """
    discount_type: None | str | Unset = UNSET
    """ Kiểu giảm giá: `PERCENT` theo %, `AMOUNT` theo số tiền """
    discount_value: float | Unset = UNSET
    """ Mức giảm, hiểu theo `discountType` """
    order_discount_allocated: int | Unset = UNSET
    """ Phần giảm giá cả đơn chia cho dòng này, VND """
    taxable_amount: int | Unset = UNSET
    """ Tiền tính thuế, VND """
    vat_amount: int | Unset = UNSET
    """ Tiền thuế GTGT, VND """
    returned_quantity: int | Unset = UNSET
    """ Số đã trả """
    returned_amount: int | Unset = UNSET
    """ Tiền hàng đã trả lại, VND """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        kind: None | str | Unset
        if isinstance(self.kind, Unset):
            kind = UNSET
        else:
            kind = self.kind

        product_id: None | str | Unset
        if isinstance(self.product_id, Unset):
            product_id = UNSET
        elif isinstance(self.product_id, UUID):
            product_id = str(self.product_id)
        else:
            product_id = self.product_id

        variant_id: None | str | Unset
        if isinstance(self.variant_id, Unset):
            variant_id = UNSET
        elif isinstance(self.variant_id, UUID):
            variant_id = str(self.variant_id)
        else:
            variant_id = self.variant_id

        addon_id: None | str | Unset
        if isinstance(self.addon_id, Unset):
            addon_id = UNSET
        elif isinstance(self.addon_id, UUID):
            addon_id = str(self.addon_id)
        else:
            addon_id = self.addon_id

        sku: None | str | Unset
        if isinstance(self.sku, Unset):
            sku = UNSET
        else:
            sku = self.sku

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        unit_code: None | str | Unset
        if isinstance(self.unit_code, Unset):
            unit_code = UNSET
        else:
            unit_code = self.unit_code

        quantity = self.quantity

        unit_price = self.unit_price

        vat_percent = self.vat_percent

        discount_amount = self.discount_amount

        line_total = self.line_total

        discount_type: None | str | Unset
        if isinstance(self.discount_type, Unset):
            discount_type = UNSET
        else:
            discount_type = self.discount_type

        discount_value = self.discount_value

        order_discount_allocated = self.order_discount_allocated

        taxable_amount = self.taxable_amount

        vat_amount = self.vat_amount

        returned_quantity = self.returned_quantity

        returned_amount = self.returned_amount


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if kind is not UNSET:
            field_dict["kind"] = kind
        if product_id is not UNSET:
            field_dict["productId"] = product_id
        if variant_id is not UNSET:
            field_dict["variantId"] = variant_id
        if addon_id is not UNSET:
            field_dict["addonId"] = addon_id
        if sku is not UNSET:
            field_dict["sku"] = sku
        if name is not UNSET:
            field_dict["name"] = name
        if unit_code is not UNSET:
            field_dict["unitCode"] = unit_code
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if unit_price is not UNSET:
            field_dict["unitPrice"] = unit_price
        if vat_percent is not UNSET:
            field_dict["vatPercent"] = vat_percent
        if discount_amount is not UNSET:
            field_dict["discountAmount"] = discount_amount
        if line_total is not UNSET:
            field_dict["lineTotal"] = line_total
        if discount_type is not UNSET:
            field_dict["discountType"] = discount_type
        if discount_value is not UNSET:
            field_dict["discountValue"] = discount_value
        if order_discount_allocated is not UNSET:
            field_dict["orderDiscountAllocated"] = order_discount_allocated
        if taxable_amount is not UNSET:
            field_dict["taxableAmount"] = taxable_amount
        if vat_amount is not UNSET:
            field_dict["vatAmount"] = vat_amount
        if returned_quantity is not UNSET:
            field_dict["returnedQuantity"] = returned_quantity
        if returned_amount is not UNSET:
            field_dict["returnedAmount"] = returned_amount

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




        def _parse_kind(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        kind = _parse_kind(d.pop("kind", UNSET))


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


        def _parse_addon_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                addon_id_type_0 = UUID(data)



                return addon_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        addon_id = _parse_addon_id(d.pop("addonId", UNSET))


        def _parse_sku(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sku = _parse_sku(d.pop("sku", UNSET))


        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_unit_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit_code = _parse_unit_code(d.pop("unitCode", UNSET))


        quantity = d.pop("quantity", UNSET)

        unit_price = d.pop("unitPrice", UNSET)

        vat_percent = d.pop("vatPercent", UNSET)

        discount_amount = d.pop("discountAmount", UNSET)

        line_total = d.pop("lineTotal", UNSET)

        def _parse_discount_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        discount_type = _parse_discount_type(d.pop("discountType", UNSET))


        discount_value = d.pop("discountValue", UNSET)

        order_discount_allocated = d.pop("orderDiscountAllocated", UNSET)

        taxable_amount = d.pop("taxableAmount", UNSET)

        vat_amount = d.pop("vatAmount", UNSET)

        returned_quantity = d.pop("returnedQuantity", UNSET)

        returned_amount = d.pop("returnedAmount", UNSET)

        pro_shop_order_item_dto = cls(
            id=id,
            kind=kind,
            product_id=product_id,
            variant_id=variant_id,
            addon_id=addon_id,
            sku=sku,
            name=name,
            unit_code=unit_code,
            quantity=quantity,
            unit_price=unit_price,
            vat_percent=vat_percent,
            discount_amount=discount_amount,
            line_total=line_total,
            discount_type=discount_type,
            discount_value=discount_value,
            order_discount_allocated=order_discount_allocated,
            taxable_amount=taxable_amount,
            vat_amount=vat_amount,
            returned_quantity=returned_quantity,
            returned_amount=returned_amount,
        )

        return pro_shop_order_item_dto

