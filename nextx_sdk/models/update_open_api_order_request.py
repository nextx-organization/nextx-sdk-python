from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.open_api_order_item_request import OpenApiOrderItemRequest
  from ..models.update_open_api_order_request_custom_fields_type_0 import UpdateOpenApiOrderRequestCustomFieldsType0





T = TypeVar("T", bound="UpdateOpenApiOrderRequest")



@_attrs_define
class UpdateOpenApiOrderRequest:
    

    items: list[OpenApiOrderItemRequest] | None | Unset = UNSET
    """ Các dòng hàng """
    discount_amount: float | None | Unset = UNSET
    """ Tiền giảm giá, VND """
    shipping_fee: float | None | Unset = UNSET
    """ Phí giao hàng, VND """
    shipping_discount: float | None | Unset = UNSET
    """ Tiền giảm phí giao, VND """
    cod_amount: float | None | Unset = UNSET
    """ Tiền thu hộ khi giao, VND """
    notes: None | str | Unset = UNSET
    """ Ghi chú """
    delivery_name: None | str | Unset = UNSET
    """ Tên người nhận """
    delivery_phone: None | str | Unset = UNSET
    """ Số điện thoại người nhận """
    delivery_address_line: None | str | Unset = UNSET
    """ Địa chỉ giao: số nhà, tên đường """
    delivery_province: None | str | Unset = UNSET
    """ Tỉnh, thành nơi giao """
    delivery_ward: None | str | Unset = UNSET
    """ Phường, xã nơi giao """
    delivery_province_code: None | str | Unset = UNSET
    """ Mã tỉnh, thành nơi giao """
    delivery_ward_code: None | str | Unset = UNSET
    """ Mã phường, xã nơi giao """
    custom_fields: None | Unset | UpdateOpenApiOrderRequestCustomFieldsType0 = UNSET
    """ Giá trị các trường tuỳ chỉnh, dạng mã trường và giá trị """
    source: None | str | Unset = UNSET
    """ Nguồn """





    def to_dict(self) -> dict[str, Any]:
        from ..models.open_api_order_item_request import OpenApiOrderItemRequest # noqa: PLC0415
        from ..models.update_open_api_order_request_custom_fields_type_0 import UpdateOpenApiOrderRequestCustomFieldsType0 # noqa: PLC0415
        items: list[dict[str, Any]] | None | Unset
        if isinstance(self.items, Unset):
            items = UNSET
        elif isinstance(self.items, list):
            items = []
            for items_type_0_item_data in self.items:
                items_type_0_item = items_type_0_item_data.to_dict()
                items.append(items_type_0_item)


        else:
            items = self.items

        discount_amount: float | None | Unset
        if isinstance(self.discount_amount, Unset):
            discount_amount = UNSET
        else:
            discount_amount = self.discount_amount

        shipping_fee: float | None | Unset
        if isinstance(self.shipping_fee, Unset):
            shipping_fee = UNSET
        else:
            shipping_fee = self.shipping_fee

        shipping_discount: float | None | Unset
        if isinstance(self.shipping_discount, Unset):
            shipping_discount = UNSET
        else:
            shipping_discount = self.shipping_discount

        cod_amount: float | None | Unset
        if isinstance(self.cod_amount, Unset):
            cod_amount = UNSET
        else:
            cod_amount = self.cod_amount

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        delivery_name: None | str | Unset
        if isinstance(self.delivery_name, Unset):
            delivery_name = UNSET
        else:
            delivery_name = self.delivery_name

        delivery_phone: None | str | Unset
        if isinstance(self.delivery_phone, Unset):
            delivery_phone = UNSET
        else:
            delivery_phone = self.delivery_phone

        delivery_address_line: None | str | Unset
        if isinstance(self.delivery_address_line, Unset):
            delivery_address_line = UNSET
        else:
            delivery_address_line = self.delivery_address_line

        delivery_province: None | str | Unset
        if isinstance(self.delivery_province, Unset):
            delivery_province = UNSET
        else:
            delivery_province = self.delivery_province

        delivery_ward: None | str | Unset
        if isinstance(self.delivery_ward, Unset):
            delivery_ward = UNSET
        else:
            delivery_ward = self.delivery_ward

        delivery_province_code: None | str | Unset
        if isinstance(self.delivery_province_code, Unset):
            delivery_province_code = UNSET
        else:
            delivery_province_code = self.delivery_province_code

        delivery_ward_code: None | str | Unset
        if isinstance(self.delivery_ward_code, Unset):
            delivery_ward_code = UNSET
        else:
            delivery_ward_code = self.delivery_ward_code

        custom_fields: dict[str, Any] | None | Unset
        if isinstance(self.custom_fields, Unset):
            custom_fields = UNSET
        elif isinstance(self.custom_fields, UpdateOpenApiOrderRequestCustomFieldsType0):
            custom_fields = self.custom_fields.to_dict()
        else:
            custom_fields = self.custom_fields

        source: None | str | Unset
        if isinstance(self.source, Unset):
            source = UNSET
        else:
            source = self.source


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if items is not UNSET:
            field_dict["items"] = items
        if discount_amount is not UNSET:
            field_dict["discountAmount"] = discount_amount
        if shipping_fee is not UNSET:
            field_dict["shippingFee"] = shipping_fee
        if shipping_discount is not UNSET:
            field_dict["shippingDiscount"] = shipping_discount
        if cod_amount is not UNSET:
            field_dict["codAmount"] = cod_amount
        if notes is not UNSET:
            field_dict["notes"] = notes
        if delivery_name is not UNSET:
            field_dict["deliveryName"] = delivery_name
        if delivery_phone is not UNSET:
            field_dict["deliveryPhone"] = delivery_phone
        if delivery_address_line is not UNSET:
            field_dict["deliveryAddressLine"] = delivery_address_line
        if delivery_province is not UNSET:
            field_dict["deliveryProvince"] = delivery_province
        if delivery_ward is not UNSET:
            field_dict["deliveryWard"] = delivery_ward
        if delivery_province_code is not UNSET:
            field_dict["deliveryProvinceCode"] = delivery_province_code
        if delivery_ward_code is not UNSET:
            field_dict["deliveryWardCode"] = delivery_ward_code
        if custom_fields is not UNSET:
            field_dict["customFields"] = custom_fields
        if source is not UNSET:
            field_dict["source"] = source

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.open_api_order_item_request import OpenApiOrderItemRequest # noqa: PLC0415
        from ..models.update_open_api_order_request_custom_fields_type_0 import UpdateOpenApiOrderRequestCustomFieldsType0 # noqa: PLC0415
        d = dict(src_dict)
        def _parse_items(data: object) -> list[OpenApiOrderItemRequest] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                items_type_0 = []
                _items_type_0 = data
                for items_type_0_item_data in (_items_type_0):
                    items_type_0_item = OpenApiOrderItemRequest.from_dict(items_type_0_item_data)



                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[OpenApiOrderItemRequest] | None | Unset, data)

        items = _parse_items(d.pop("items", UNSET))


        def _parse_discount_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        discount_amount = _parse_discount_amount(d.pop("discountAmount", UNSET))


        def _parse_shipping_fee(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        shipping_fee = _parse_shipping_fee(d.pop("shippingFee", UNSET))


        def _parse_shipping_discount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        shipping_discount = _parse_shipping_discount(d.pop("shippingDiscount", UNSET))


        def _parse_cod_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        cod_amount = _parse_cod_amount(d.pop("codAmount", UNSET))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        def _parse_delivery_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        delivery_name = _parse_delivery_name(d.pop("deliveryName", UNSET))


        def _parse_delivery_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        delivery_phone = _parse_delivery_phone(d.pop("deliveryPhone", UNSET))


        def _parse_delivery_address_line(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        delivery_address_line = _parse_delivery_address_line(d.pop("deliveryAddressLine", UNSET))


        def _parse_delivery_province(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        delivery_province = _parse_delivery_province(d.pop("deliveryProvince", UNSET))


        def _parse_delivery_ward(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        delivery_ward = _parse_delivery_ward(d.pop("deliveryWard", UNSET))


        def _parse_delivery_province_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        delivery_province_code = _parse_delivery_province_code(d.pop("deliveryProvinceCode", UNSET))


        def _parse_delivery_ward_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        delivery_ward_code = _parse_delivery_ward_code(d.pop("deliveryWardCode", UNSET))


        def _parse_custom_fields(data: object) -> None | Unset | UpdateOpenApiOrderRequestCustomFieldsType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                custom_fields_type_0 = UpdateOpenApiOrderRequestCustomFieldsType0.from_dict(data)



                return custom_fields_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateOpenApiOrderRequestCustomFieldsType0, data)

        custom_fields = _parse_custom_fields(d.pop("customFields", UNSET))


        def _parse_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source = _parse_source(d.pop("source", UNSET))


        update_open_api_order_request = cls(
            items=items,
            discount_amount=discount_amount,
            shipping_fee=shipping_fee,
            shipping_discount=shipping_discount,
            cod_amount=cod_amount,
            notes=notes,
            delivery_name=delivery_name,
            delivery_phone=delivery_phone,
            delivery_address_line=delivery_address_line,
            delivery_province=delivery_province,
            delivery_ward=delivery_ward,
            delivery_province_code=delivery_province_code,
            delivery_ward_code=delivery_ward_code,
            custom_fields=custom_fields,
            source=source,
        )

        return update_open_api_order_request

