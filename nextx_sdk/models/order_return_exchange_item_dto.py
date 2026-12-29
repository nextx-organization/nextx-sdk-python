from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="OrderReturnExchangeItemDto")



@_attrs_define
class OrderReturnExchangeItemDto:
    

    product_id: UUID | Unset = UNSET
    """ Id sản phẩm """
    variant_id: None | Unset | UUID = UNSET
    """ Id biến thể sản phẩm """
    product_name: None | str | Unset = UNSET
    """ Tên sản phẩm """
    unit_code: None | str | Unset = UNSET
    """ Mã đơn vị tính """
    quantity: float | Unset = UNSET
    """ Số lượng """
    unit_price: float | Unset = UNSET
    """ Đơn giá, VND """
    discount_amount: float | Unset = UNSET
    """ Tiền giảm giá, VND """
    subtotal: float | Unset = UNSET
    """ Tạm tính, VND """
    discount_type: None | str | Unset = UNSET
    """ Kiểu giảm giá: `PERCENT` theo %, `AMOUNT` theo số tiền """
    discount_rate: float | None | Unset = UNSET
    """ Tỷ lệ giảm, % """
    sku: None | str | Unset = UNSET
    """ Mã hàng """
    unit_name: None | str | Unset = UNSET
    """ Tên đơn vị tính """
    tax_rate: float | Unset = UNSET
    """ Thuế suất, % """
    lot_id: None | Unset | UUID = UNSET
    """ Id lô hàng """
    lot_number: None | str | Unset = UNSET
    """ Số lô """
    imei_serial: None | str | Unset = UNSET
    """ Số IMEI hoặc serial """
    tracking_type: None | str | Unset = UNSET
    """ Cách quản lý tồn, ví dụ `STANDARD` thường, `LOT` theo lô, `SERVICE` dịch vụ """





    def to_dict(self) -> dict[str, Any]:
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

        product_name: None | str | Unset
        if isinstance(self.product_name, Unset):
            product_name = UNSET
        else:
            product_name = self.product_name

        unit_code: None | str | Unset
        if isinstance(self.unit_code, Unset):
            unit_code = UNSET
        else:
            unit_code = self.unit_code

        quantity = self.quantity

        unit_price = self.unit_price

        discount_amount = self.discount_amount

        subtotal = self.subtotal

        discount_type: None | str | Unset
        if isinstance(self.discount_type, Unset):
            discount_type = UNSET
        else:
            discount_type = self.discount_type

        discount_rate: float | None | Unset
        if isinstance(self.discount_rate, Unset):
            discount_rate = UNSET
        else:
            discount_rate = self.discount_rate

        sku: None | str | Unset
        if isinstance(self.sku, Unset):
            sku = UNSET
        else:
            sku = self.sku

        unit_name: None | str | Unset
        if isinstance(self.unit_name, Unset):
            unit_name = UNSET
        else:
            unit_name = self.unit_name

        tax_rate = self.tax_rate

        lot_id: None | str | Unset
        if isinstance(self.lot_id, Unset):
            lot_id = UNSET
        elif isinstance(self.lot_id, UUID):
            lot_id = str(self.lot_id)
        else:
            lot_id = self.lot_id

        lot_number: None | str | Unset
        if isinstance(self.lot_number, Unset):
            lot_number = UNSET
        else:
            lot_number = self.lot_number

        imei_serial: None | str | Unset
        if isinstance(self.imei_serial, Unset):
            imei_serial = UNSET
        else:
            imei_serial = self.imei_serial

        tracking_type: None | str | Unset
        if isinstance(self.tracking_type, Unset):
            tracking_type = UNSET
        else:
            tracking_type = self.tracking_type


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if product_id is not UNSET:
            field_dict["productId"] = product_id
        if variant_id is not UNSET:
            field_dict["variantId"] = variant_id
        if product_name is not UNSET:
            field_dict["productName"] = product_name
        if unit_code is not UNSET:
            field_dict["unitCode"] = unit_code
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if unit_price is not UNSET:
            field_dict["unitPrice"] = unit_price
        if discount_amount is not UNSET:
            field_dict["discountAmount"] = discount_amount
        if subtotal is not UNSET:
            field_dict["subtotal"] = subtotal
        if discount_type is not UNSET:
            field_dict["discountType"] = discount_type
        if discount_rate is not UNSET:
            field_dict["discountRate"] = discount_rate
        if sku is not UNSET:
            field_dict["sku"] = sku
        if unit_name is not UNSET:
            field_dict["unitName"] = unit_name
        if tax_rate is not UNSET:
            field_dict["taxRate"] = tax_rate
        if lot_id is not UNSET:
            field_dict["lotId"] = lot_id
        if lot_number is not UNSET:
            field_dict["lotNumber"] = lot_number
        if imei_serial is not UNSET:
            field_dict["imeiSerial"] = imei_serial
        if tracking_type is not UNSET:
            field_dict["trackingType"] = tracking_type

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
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


        def _parse_product_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        product_name = _parse_product_name(d.pop("productName", UNSET))


        def _parse_unit_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit_code = _parse_unit_code(d.pop("unitCode", UNSET))


        quantity = d.pop("quantity", UNSET)

        unit_price = d.pop("unitPrice", UNSET)

        discount_amount = d.pop("discountAmount", UNSET)

        subtotal = d.pop("subtotal", UNSET)

        def _parse_discount_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        discount_type = _parse_discount_type(d.pop("discountType", UNSET))


        def _parse_discount_rate(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        discount_rate = _parse_discount_rate(d.pop("discountRate", UNSET))


        def _parse_sku(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sku = _parse_sku(d.pop("sku", UNSET))


        def _parse_unit_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit_name = _parse_unit_name(d.pop("unitName", UNSET))


        tax_rate = d.pop("taxRate", UNSET)

        def _parse_lot_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                lot_id_type_0 = UUID(data)



                return lot_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        lot_id = _parse_lot_id(d.pop("lotId", UNSET))


        def _parse_lot_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lot_number = _parse_lot_number(d.pop("lotNumber", UNSET))


        def _parse_imei_serial(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        imei_serial = _parse_imei_serial(d.pop("imeiSerial", UNSET))


        def _parse_tracking_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tracking_type = _parse_tracking_type(d.pop("trackingType", UNSET))


        order_return_exchange_item_dto = cls(
            product_id=product_id,
            variant_id=variant_id,
            product_name=product_name,
            unit_code=unit_code,
            quantity=quantity,
            unit_price=unit_price,
            discount_amount=discount_amount,
            subtotal=subtotal,
            discount_type=discount_type,
            discount_rate=discount_rate,
            sku=sku,
            unit_name=unit_name,
            tax_rate=tax_rate,
            lot_id=lot_id,
            lot_number=lot_number,
            imei_serial=imei_serial,
            tracking_type=tracking_type,
        )

        return order_return_exchange_item_dto

