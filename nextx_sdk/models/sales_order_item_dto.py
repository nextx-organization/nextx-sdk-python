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
  from ..models.kit_component_serial_request import KitComponentSerialRequest





T = TypeVar("T", bound="SalesOrderItemDto")



@_attrs_define
class SalesOrderItemDto:
    

    product_id: UUID | Unset = UNSET
    """ Id sản phẩm """
    product_name: None | str | Unset = UNSET
    """ Tên sản phẩm """
    product_sku: None | str | Unset = UNSET
    """ Mã hàng """
    unit_code: None | str | Unset = UNSET
    """ Mã đơn vị tính """
    quantity: float | Unset = UNSET
    """ Số lượng """
    unit_price: float | Unset = UNSET
    """ Đơn giá, VND """
    discount_amount: float | Unset = UNSET
    """ Tiền giảm giá, VND """
    tax_amount: float | Unset = UNSET
    """ Tiền thuế, VND """
    subtotal: float | Unset = UNSET
    """ Tạm tính, VND """
    total: float | Unset = UNSET
    """ Tổng cộng """
    tax_rate: float | Unset = UNSET
    """ Thuế suất, % """
    discount_percent: float | Unset = UNSET
    """ Phần trăm giảm giá """
    product_code: None | str | Unset = UNSET
    """ Mã sản phẩm """
    unit_name: None | str | Unset = UNSET
    """ Tên đơn vị tính """
    variant_id: None | str | Unset = UNSET
    """ Id biến thể sản phẩm """
    variant_name: None | str | Unset = UNSET
    """ Tên biến thể """
    lot_id: None | str | Unset = UNSET
    """ Id lô hàng """
    lot_number: None | str | Unset = UNSET
    """ Số lô """
    imei_serial: None | str | Unset = UNSET
    """ Số IMEI hoặc serial """
    is_gift: bool | Unset = UNSET
    """ Là hàng tặng """
    component_serials: list[KitComponentSerialRequest] | None | Unset = UNSET
    """ Serial của từng món trong combo """
    imei_serials: list[str] | None | Unset = UNSET
    """ Các số IMEI hoặc serial """
    line_id: None | Unset | UUID = UNSET
    """ Id dòng """
    remaining_convert_qty: float | None | Unset = UNSET
    """ Số còn chuyển được thành đơn bán """





    def to_dict(self) -> dict[str, Any]:
        from ..models.kit_component_serial_request import KitComponentSerialRequest # noqa: PLC0415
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

        unit_code: None | str | Unset
        if isinstance(self.unit_code, Unset):
            unit_code = UNSET
        else:
            unit_code = self.unit_code

        quantity = self.quantity

        unit_price = self.unit_price

        discount_amount = self.discount_amount

        tax_amount = self.tax_amount

        subtotal = self.subtotal

        total = self.total

        tax_rate = self.tax_rate

        discount_percent = self.discount_percent

        product_code: None | str | Unset
        if isinstance(self.product_code, Unset):
            product_code = UNSET
        else:
            product_code = self.product_code

        unit_name: None | str | Unset
        if isinstance(self.unit_name, Unset):
            unit_name = UNSET
        else:
            unit_name = self.unit_name

        variant_id: None | str | Unset
        if isinstance(self.variant_id, Unset):
            variant_id = UNSET
        else:
            variant_id = self.variant_id

        variant_name: None | str | Unset
        if isinstance(self.variant_name, Unset):
            variant_name = UNSET
        else:
            variant_name = self.variant_name

        lot_id: None | str | Unset
        if isinstance(self.lot_id, Unset):
            lot_id = UNSET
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

        is_gift = self.is_gift

        component_serials: list[dict[str, Any]] | None | Unset
        if isinstance(self.component_serials, Unset):
            component_serials = UNSET
        elif isinstance(self.component_serials, list):
            component_serials = []
            for component_serials_type_0_item_data in self.component_serials:
                component_serials_type_0_item = component_serials_type_0_item_data.to_dict()
                component_serials.append(component_serials_type_0_item)


        else:
            component_serials = self.component_serials

        imei_serials: list[str] | None | Unset
        if isinstance(self.imei_serials, Unset):
            imei_serials = UNSET
        elif isinstance(self.imei_serials, list):
            imei_serials = self.imei_serials


        else:
            imei_serials = self.imei_serials

        line_id: None | str | Unset
        if isinstance(self.line_id, Unset):
            line_id = UNSET
        elif isinstance(self.line_id, UUID):
            line_id = str(self.line_id)
        else:
            line_id = self.line_id

        remaining_convert_qty: float | None | Unset
        if isinstance(self.remaining_convert_qty, Unset):
            remaining_convert_qty = UNSET
        else:
            remaining_convert_qty = self.remaining_convert_qty


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if product_id is not UNSET:
            field_dict["productId"] = product_id
        if product_name is not UNSET:
            field_dict["productName"] = product_name
        if product_sku is not UNSET:
            field_dict["productSku"] = product_sku
        if unit_code is not UNSET:
            field_dict["unitCode"] = unit_code
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if unit_price is not UNSET:
            field_dict["unitPrice"] = unit_price
        if discount_amount is not UNSET:
            field_dict["discountAmount"] = discount_amount
        if tax_amount is not UNSET:
            field_dict["taxAmount"] = tax_amount
        if subtotal is not UNSET:
            field_dict["subtotal"] = subtotal
        if total is not UNSET:
            field_dict["total"] = total
        if tax_rate is not UNSET:
            field_dict["taxRate"] = tax_rate
        if discount_percent is not UNSET:
            field_dict["discountPercent"] = discount_percent
        if product_code is not UNSET:
            field_dict["productCode"] = product_code
        if unit_name is not UNSET:
            field_dict["unitName"] = unit_name
        if variant_id is not UNSET:
            field_dict["variantId"] = variant_id
        if variant_name is not UNSET:
            field_dict["variantName"] = variant_name
        if lot_id is not UNSET:
            field_dict["lotId"] = lot_id
        if lot_number is not UNSET:
            field_dict["lotNumber"] = lot_number
        if imei_serial is not UNSET:
            field_dict["imeiSerial"] = imei_serial
        if is_gift is not UNSET:
            field_dict["isGift"] = is_gift
        if component_serials is not UNSET:
            field_dict["componentSerials"] = component_serials
        if imei_serials is not UNSET:
            field_dict["imeiSerials"] = imei_serials
        if line_id is not UNSET:
            field_dict["lineId"] = line_id
        if remaining_convert_qty is not UNSET:
            field_dict["remainingConvertQty"] = remaining_convert_qty

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.kit_component_serial_request import KitComponentSerialRequest # noqa: PLC0415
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

        tax_amount = d.pop("taxAmount", UNSET)

        subtotal = d.pop("subtotal", UNSET)

        total = d.pop("total", UNSET)

        tax_rate = d.pop("taxRate", UNSET)

        discount_percent = d.pop("discountPercent", UNSET)

        def _parse_product_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        product_code = _parse_product_code(d.pop("productCode", UNSET))


        def _parse_unit_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit_name = _parse_unit_name(d.pop("unitName", UNSET))


        def _parse_variant_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        variant_id = _parse_variant_id(d.pop("variantId", UNSET))


        def _parse_variant_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        variant_name = _parse_variant_name(d.pop("variantName", UNSET))


        def _parse_lot_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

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


        is_gift = d.pop("isGift", UNSET)

        def _parse_component_serials(data: object) -> list[KitComponentSerialRequest] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                component_serials_type_0 = []
                _component_serials_type_0 = data
                for component_serials_type_0_item_data in (_component_serials_type_0):
                    component_serials_type_0_item = KitComponentSerialRequest.from_dict(component_serials_type_0_item_data)



                    component_serials_type_0.append(component_serials_type_0_item)

                return component_serials_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[KitComponentSerialRequest] | None | Unset, data)

        component_serials = _parse_component_serials(d.pop("componentSerials", UNSET))


        def _parse_imei_serials(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                imei_serials_type_0 = cast(list[str], data)

                return imei_serials_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        imei_serials = _parse_imei_serials(d.pop("imeiSerials", UNSET))


        def _parse_line_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                line_id_type_0 = UUID(data)



                return line_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        line_id = _parse_line_id(d.pop("lineId", UNSET))


        def _parse_remaining_convert_qty(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        remaining_convert_qty = _parse_remaining_convert_qty(d.pop("remainingConvertQty", UNSET))


        sales_order_item_dto = cls(
            product_id=product_id,
            product_name=product_name,
            product_sku=product_sku,
            unit_code=unit_code,
            quantity=quantity,
            unit_price=unit_price,
            discount_amount=discount_amount,
            tax_amount=tax_amount,
            subtotal=subtotal,
            total=total,
            tax_rate=tax_rate,
            discount_percent=discount_percent,
            product_code=product_code,
            unit_name=unit_name,
            variant_id=variant_id,
            variant_name=variant_name,
            lot_id=lot_id,
            lot_number=lot_number,
            imei_serial=imei_serial,
            is_gift=is_gift,
            component_serials=component_serials,
            imei_serials=imei_serials,
            line_id=line_id,
            remaining_convert_qty=remaining_convert_qty,
        )

        return sales_order_item_dto

