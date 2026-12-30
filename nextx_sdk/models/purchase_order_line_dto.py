from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="PurchaseOrderLineDto")



@_attrs_define
class PurchaseOrderLineDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    product_id: UUID | Unset = UNSET
    """ Id sản phẩm """
    sku_id: None | Unset | UUID = UNSET
    """ Id mã hàng """
    variant_id: None | Unset | UUID = UNSET
    """ Id biến thể sản phẩm """
    product_name: None | str | Unset = UNSET
    """ Tên sản phẩm """
    sku: None | str | Unset = UNSET
    """ Mã hàng """
    variant_name: None | str | Unset = UNSET
    """ Tên biến thể """
    unit_code: None | str | Unset = UNSET
    """ Mã đơn vị tính """
    quantity: float | Unset = UNSET
    """ Số lượng """
    received_quantity: float | Unset = UNSET
    """ Số đã nhận """
    remaining_quantity: float | Unset = UNSET
    """ Số còn lại """
    unit_cost: float | Unset = UNSET
    """ Giá nhập mỗi đơn vị, VND """
    total: float | Unset = UNSET
    """ Tổng cộng """
    vat_rate: float | None | Unset = UNSET
    """ Thuế suất GTGT, % """
    is_lot_tracked: bool | Unset = UNSET
    """ Quản lý theo lô """
    is_serial_tracked: bool | Unset = UNSET
    """ Quản lý theo serial """
    line_discount_amount: float | Unset = UNSET
    """ Tiền giảm trên các dòng, VND """
    line_discount_type: None | str | Unset = UNSET
    """ Kiểu giảm của dòng """
    product_item_code: None | str | Unset = UNSET
    """ Mã hàng """
    sku_code: None | str | Unset = UNSET
    """ Mã hàng """
    conversion_to_base: float | Unset = UNSET
    """ Một đơn vị này bằng bao nhiêu đơn vị cơ bản """
    price_includes_vat: bool | None | Unset = UNSET
    """ Giá đã gồm thuế GTGT """
    vat_amount: float | Unset = UNSET
    """ Tiền thuế GTGT, VND """
    line_grand_total: float | Unset = UNSET
    """ Tổng của dòng, VND """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        product_id: str | Unset = UNSET
        if not isinstance(self.product_id, Unset):
            product_id = str(self.product_id)

        sku_id: None | str | Unset
        if isinstance(self.sku_id, Unset):
            sku_id = UNSET
        elif isinstance(self.sku_id, UUID):
            sku_id = str(self.sku_id)
        else:
            sku_id = self.sku_id

        variant_id: None | str | Unset
        if isinstance(self.variant_id, Unset):
            variant_id = UNSET
        elif isinstance(self.variant_id, UUID):
            variant_id = str(self.variant_id)
        else:
            variant_id = self.variant_id

        product_name: None | str | Unset
        if isinstance(self.product_name, Unset):
            product_name = UNSET
        else:
            product_name = self.product_name

        sku: None | str | Unset
        if isinstance(self.sku, Unset):
            sku = UNSET
        else:
            sku = self.sku

        variant_name: None | str | Unset
        if isinstance(self.variant_name, Unset):
            variant_name = UNSET
        else:
            variant_name = self.variant_name

        unit_code: None | str | Unset
        if isinstance(self.unit_code, Unset):
            unit_code = UNSET
        else:
            unit_code = self.unit_code

        quantity = self.quantity

        received_quantity = self.received_quantity

        remaining_quantity = self.remaining_quantity

        unit_cost = self.unit_cost

        total = self.total

        vat_rate: float | None | Unset
        if isinstance(self.vat_rate, Unset):
            vat_rate = UNSET
        else:
            vat_rate = self.vat_rate

        is_lot_tracked = self.is_lot_tracked

        is_serial_tracked = self.is_serial_tracked

        line_discount_amount = self.line_discount_amount

        line_discount_type: None | str | Unset
        if isinstance(self.line_discount_type, Unset):
            line_discount_type = UNSET
        else:
            line_discount_type = self.line_discount_type

        product_item_code: None | str | Unset
        if isinstance(self.product_item_code, Unset):
            product_item_code = UNSET
        else:
            product_item_code = self.product_item_code

        sku_code: None | str | Unset
        if isinstance(self.sku_code, Unset):
            sku_code = UNSET
        else:
            sku_code = self.sku_code

        conversion_to_base = self.conversion_to_base

        price_includes_vat: bool | None | Unset
        if isinstance(self.price_includes_vat, Unset):
            price_includes_vat = UNSET
        else:
            price_includes_vat = self.price_includes_vat

        vat_amount = self.vat_amount

        line_grand_total = self.line_grand_total


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if product_id is not UNSET:
            field_dict["productId"] = product_id
        if sku_id is not UNSET:
            field_dict["skuId"] = sku_id
        if variant_id is not UNSET:
            field_dict["variantId"] = variant_id
        if product_name is not UNSET:
            field_dict["productName"] = product_name
        if sku is not UNSET:
            field_dict["sku"] = sku
        if variant_name is not UNSET:
            field_dict["variantName"] = variant_name
        if unit_code is not UNSET:
            field_dict["unitCode"] = unit_code
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if received_quantity is not UNSET:
            field_dict["receivedQuantity"] = received_quantity
        if remaining_quantity is not UNSET:
            field_dict["remainingQuantity"] = remaining_quantity
        if unit_cost is not UNSET:
            field_dict["unitCost"] = unit_cost
        if total is not UNSET:
            field_dict["total"] = total
        if vat_rate is not UNSET:
            field_dict["vatRate"] = vat_rate
        if is_lot_tracked is not UNSET:
            field_dict["isLotTracked"] = is_lot_tracked
        if is_serial_tracked is not UNSET:
            field_dict["isSerialTracked"] = is_serial_tracked
        if line_discount_amount is not UNSET:
            field_dict["lineDiscountAmount"] = line_discount_amount
        if line_discount_type is not UNSET:
            field_dict["lineDiscountType"] = line_discount_type
        if product_item_code is not UNSET:
            field_dict["productItemCode"] = product_item_code
        if sku_code is not UNSET:
            field_dict["skuCode"] = sku_code
        if conversion_to_base is not UNSET:
            field_dict["conversionToBase"] = conversion_to_base
        if price_includes_vat is not UNSET:
            field_dict["priceIncludesVat"] = price_includes_vat
        if vat_amount is not UNSET:
            field_dict["vatAmount"] = vat_amount
        if line_grand_total is not UNSET:
            field_dict["lineGrandTotal"] = line_grand_total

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




        def _parse_sku_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sku_id_type_0 = UUID(data)



                return sku_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        sku_id = _parse_sku_id(d.pop("skuId", UNSET))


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


        def _parse_product_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        product_name = _parse_product_name(d.pop("productName", UNSET))


        def _parse_sku(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sku = _parse_sku(d.pop("sku", UNSET))


        def _parse_variant_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        variant_name = _parse_variant_name(d.pop("variantName", UNSET))


        def _parse_unit_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit_code = _parse_unit_code(d.pop("unitCode", UNSET))


        quantity = d.pop("quantity", UNSET)

        received_quantity = d.pop("receivedQuantity", UNSET)

        remaining_quantity = d.pop("remainingQuantity", UNSET)

        unit_cost = d.pop("unitCost", UNSET)

        total = d.pop("total", UNSET)

        def _parse_vat_rate(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        vat_rate = _parse_vat_rate(d.pop("vatRate", UNSET))


        is_lot_tracked = d.pop("isLotTracked", UNSET)

        is_serial_tracked = d.pop("isSerialTracked", UNSET)

        line_discount_amount = d.pop("lineDiscountAmount", UNSET)

        def _parse_line_discount_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        line_discount_type = _parse_line_discount_type(d.pop("lineDiscountType", UNSET))


        def _parse_product_item_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        product_item_code = _parse_product_item_code(d.pop("productItemCode", UNSET))


        def _parse_sku_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sku_code = _parse_sku_code(d.pop("skuCode", UNSET))


        conversion_to_base = d.pop("conversionToBase", UNSET)

        def _parse_price_includes_vat(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        price_includes_vat = _parse_price_includes_vat(d.pop("priceIncludesVat", UNSET))


        vat_amount = d.pop("vatAmount", UNSET)

        line_grand_total = d.pop("lineGrandTotal", UNSET)

        purchase_order_line_dto = cls(
            id=id,
            product_id=product_id,
            sku_id=sku_id,
            variant_id=variant_id,
            product_name=product_name,
            sku=sku,
            variant_name=variant_name,
            unit_code=unit_code,
            quantity=quantity,
            received_quantity=received_quantity,
            remaining_quantity=remaining_quantity,
            unit_cost=unit_cost,
            total=total,
            vat_rate=vat_rate,
            is_lot_tracked=is_lot_tracked,
            is_serial_tracked=is_serial_tracked,
            line_discount_amount=line_discount_amount,
            line_discount_type=line_discount_type,
            product_item_code=product_item_code,
            sku_code=sku_code,
            conversion_to_base=conversion_to_base,
            price_includes_vat=price_includes_vat,
            vat_amount=vat_amount,
            line_grand_total=line_grand_total,
        )

        return purchase_order_line_dto

