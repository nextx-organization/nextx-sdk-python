from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.order_list_line_component_dto import OrderListLineComponentDto





T = TypeVar("T", bound="OrderListLineDto")



@_attrs_define
class OrderListLineDto:
    

    product_name: None | str | Unset = UNSET
    """ Tên sản phẩm """
    variant_name: None | str | Unset = UNSET
    """ Tên biến thể """
    quantity: float | Unset = UNSET
    """ Số lượng """
    unit_code: None | str | Unset = UNSET
    """ Mã đơn vị tính """
    unit_name: None | str | Unset = UNSET
    """ Tên đơn vị tính """
    unit_price: float | Unset = UNSET
    """ Đơn giá, VND """
    total: float | Unset = UNSET
    """ Tổng cộng """
    is_gift: bool | Unset = UNSET
    """ Là hàng tặng """
    returned_quantity: float | Unset = UNSET
    """ Số đã trả """
    serial_numbers: list[str] | None | Unset = UNSET
    """ Các số serial """
    components: list[OrderListLineComponentDto] | None | Unset = UNSET
    """ Các thành phần """





    def to_dict(self) -> dict[str, Any]:
        from ..models.order_list_line_component_dto import OrderListLineComponentDto # noqa: PLC0415
        product_name: None | str | Unset
        if isinstance(self.product_name, Unset):
            product_name = UNSET
        else:
            product_name = self.product_name

        variant_name: None | str | Unset
        if isinstance(self.variant_name, Unset):
            variant_name = UNSET
        else:
            variant_name = self.variant_name

        quantity = self.quantity

        unit_code: None | str | Unset
        if isinstance(self.unit_code, Unset):
            unit_code = UNSET
        else:
            unit_code = self.unit_code

        unit_name: None | str | Unset
        if isinstance(self.unit_name, Unset):
            unit_name = UNSET
        else:
            unit_name = self.unit_name

        unit_price = self.unit_price

        total = self.total

        is_gift = self.is_gift

        returned_quantity = self.returned_quantity

        serial_numbers: list[str] | None | Unset
        if isinstance(self.serial_numbers, Unset):
            serial_numbers = UNSET
        elif isinstance(self.serial_numbers, list):
            serial_numbers = self.serial_numbers


        else:
            serial_numbers = self.serial_numbers

        components: list[dict[str, Any]] | None | Unset
        if isinstance(self.components, Unset):
            components = UNSET
        elif isinstance(self.components, list):
            components = []
            for components_type_0_item_data in self.components:
                components_type_0_item = components_type_0_item_data.to_dict()
                components.append(components_type_0_item)


        else:
            components = self.components


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if product_name is not UNSET:
            field_dict["productName"] = product_name
        if variant_name is not UNSET:
            field_dict["variantName"] = variant_name
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if unit_code is not UNSET:
            field_dict["unitCode"] = unit_code
        if unit_name is not UNSET:
            field_dict["unitName"] = unit_name
        if unit_price is not UNSET:
            field_dict["unitPrice"] = unit_price
        if total is not UNSET:
            field_dict["total"] = total
        if is_gift is not UNSET:
            field_dict["isGift"] = is_gift
        if returned_quantity is not UNSET:
            field_dict["returnedQuantity"] = returned_quantity
        if serial_numbers is not UNSET:
            field_dict["serialNumbers"] = serial_numbers
        if components is not UNSET:
            field_dict["components"] = components

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.order_list_line_component_dto import OrderListLineComponentDto # noqa: PLC0415
        d = dict(src_dict)
        def _parse_product_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        product_name = _parse_product_name(d.pop("productName", UNSET))


        def _parse_variant_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        variant_name = _parse_variant_name(d.pop("variantName", UNSET))


        quantity = d.pop("quantity", UNSET)

        def _parse_unit_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit_code = _parse_unit_code(d.pop("unitCode", UNSET))


        def _parse_unit_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit_name = _parse_unit_name(d.pop("unitName", UNSET))


        unit_price = d.pop("unitPrice", UNSET)

        total = d.pop("total", UNSET)

        is_gift = d.pop("isGift", UNSET)

        returned_quantity = d.pop("returnedQuantity", UNSET)

        def _parse_serial_numbers(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                serial_numbers_type_0 = cast(list[str], data)

                return serial_numbers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        serial_numbers = _parse_serial_numbers(d.pop("serialNumbers", UNSET))


        def _parse_components(data: object) -> list[OrderListLineComponentDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                components_type_0 = []
                _components_type_0 = data
                for components_type_0_item_data in (_components_type_0):
                    components_type_0_item = OrderListLineComponentDto.from_dict(components_type_0_item_data)



                    components_type_0.append(components_type_0_item)

                return components_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[OrderListLineComponentDto] | None | Unset, data)

        components = _parse_components(d.pop("components", UNSET))


        order_list_line_dto = cls(
            product_name=product_name,
            variant_name=variant_name,
            quantity=quantity,
            unit_code=unit_code,
            unit_name=unit_name,
            unit_price=unit_price,
            total=total,
            is_gift=is_gift,
            returned_quantity=returned_quantity,
            serial_numbers=serial_numbers,
            components=components,
        )

        return order_list_line_dto

