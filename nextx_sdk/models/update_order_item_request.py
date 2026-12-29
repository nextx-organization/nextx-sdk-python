from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_order_item_request_discount_type import check_update_order_item_request_discount_type
from ..models.update_order_item_request_discount_type import UpdateOrderItemRequestDiscountType
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.kit_component_serial_request import KitComponentSerialRequest





T = TypeVar("T", bound="UpdateOrderItemRequest")



@_attrs_define
class UpdateOrderItemRequest:
    

    product_id: UUID
    """ Id sản phẩm """
    qty: float
    """ Số lượng """
    unit_price: float | Unset = UNSET
    """ Đơn giá, VND. Luôn gửi giá: thiếu thì dòng ghi giá 0 mà không báo lỗi. """
    discount_type: UpdateOrderItemRequestDiscountType | Unset = UNSET
    """ Kiểu giảm giá: `PERCENT` theo %, `AMOUNT` theo số tiền """
    discount_value: float | None | Unset = UNSET
    """ Mức giảm, hiểu theo `discountType` """
    unit_code: None | str | Unset = UNSET
    """ Mã đơn vị tính """
    variant_id: None | str | Unset = UNSET
    """ Id biến thể sản phẩm """
    lot_id: None | str | Unset = UNSET
    """ Id lô hàng """
    imei_serial: None | str | Unset = UNSET
    """ Số IMEI hoặc serial """
    component_serials: list[KitComponentSerialRequest] | None | Unset = UNSET
    """ Serial của từng món trong combo """
    imei_serials: list[str] | None | Unset = UNSET
    """ Các số IMEI hoặc serial """





    def to_dict(self) -> dict[str, Any]:
        from ..models.kit_component_serial_request import KitComponentSerialRequest # noqa: PLC0415
        product_id = str(self.product_id)

        qty = self.qty

        unit_price = self.unit_price

        discount_type: str | Unset = UNSET
        if not isinstance(self.discount_type, Unset):
            discount_type = self.discount_type


        discount_value: float | None | Unset
        if isinstance(self.discount_value, Unset):
            discount_value = UNSET
        else:
            discount_value = self.discount_value

        unit_code: None | str | Unset
        if isinstance(self.unit_code, Unset):
            unit_code = UNSET
        else:
            unit_code = self.unit_code

        variant_id: None | str | Unset
        if isinstance(self.variant_id, Unset):
            variant_id = UNSET
        else:
            variant_id = self.variant_id

        lot_id: None | str | Unset
        if isinstance(self.lot_id, Unset):
            lot_id = UNSET
        else:
            lot_id = self.lot_id

        imei_serial: None | str | Unset
        if isinstance(self.imei_serial, Unset):
            imei_serial = UNSET
        else:
            imei_serial = self.imei_serial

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


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "productId": product_id,
            "qty": qty,
        })
        if unit_price is not UNSET:
            field_dict["unitPrice"] = unit_price
        if discount_type is not UNSET:
            field_dict["discountType"] = discount_type
        if discount_value is not UNSET:
            field_dict["discountValue"] = discount_value
        if unit_code is not UNSET:
            field_dict["unitCode"] = unit_code
        if variant_id is not UNSET:
            field_dict["variantId"] = variant_id
        if lot_id is not UNSET:
            field_dict["lotId"] = lot_id
        if imei_serial is not UNSET:
            field_dict["imeiSerial"] = imei_serial
        if component_serials is not UNSET:
            field_dict["componentSerials"] = component_serials
        if imei_serials is not UNSET:
            field_dict["imeiSerials"] = imei_serials

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.kit_component_serial_request import KitComponentSerialRequest # noqa: PLC0415
        d = dict(src_dict)
        product_id = UUID(d.pop("productId"))




        qty = d.pop("qty")

        unit_price = d.pop("unitPrice", UNSET)

        _discount_type = d.pop("discountType", UNSET)
        discount_type: UpdateOrderItemRequestDiscountType | Unset
        if isinstance(_discount_type,  Unset):
            discount_type = UNSET
        else:
            discount_type = check_update_order_item_request_discount_type(_discount_type)




        def _parse_discount_value(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        discount_value = _parse_discount_value(d.pop("discountValue", UNSET))


        def _parse_unit_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit_code = _parse_unit_code(d.pop("unitCode", UNSET))


        def _parse_variant_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        variant_id = _parse_variant_id(d.pop("variantId", UNSET))


        def _parse_lot_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lot_id = _parse_lot_id(d.pop("lotId", UNSET))


        def _parse_imei_serial(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        imei_serial = _parse_imei_serial(d.pop("imeiSerial", UNSET))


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


        update_order_item_request = cls(
            product_id=product_id,
            qty=qty,
            unit_price=unit_price,
            discount_type=discount_type,
            discount_value=discount_value,
            unit_code=unit_code,
            variant_id=variant_id,
            lot_id=lot_id,
            imei_serial=imei_serial,
            component_serials=component_serials,
            imei_serials=imei_serials,
        )

        return update_order_item_request

