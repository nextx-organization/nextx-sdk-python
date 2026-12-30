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
  from ..models.update_order_item_request import UpdateOrderItemRequest





T = TypeVar("T", bound="UpdateOrderRequest")



@_attrs_define
class UpdateOrderRequest:
    

    notes: None | str | Unset = UNSET
    """ Ghi chú """
    assigned_to: None | Unset | UUID = UNSET
    """ Id người phụ trách """
    payment_method: None | str | Unset = UNSET
    """ Cách thanh toán """
    items: list[UpdateOrderItemRequest] | None | Unset = UNSET
    """ Danh sách các dòng """
    discount_type: None | str | Unset = UNSET
    """ Kiểu giảm giá: `PERCENT` theo %, `AMOUNT` theo số tiền """
    discount_value: float | None | Unset = UNSET
    """ Mức giảm, hiểu theo `discountType` """
    vat_percent: float | None | Unset = UNSET
    """ Thuế suất GTGT, % """
    vat_included: bool | None | Unset = UNSET
    """ Giá đã gồm thuế GTGT """
    vat_mode: None | str | Unset = UNSET
    """ Cách tính thuế: `per_product` theo từng hàng, `per_order` cho cả đơn """
    discount_after_vat: bool | None | Unset = UNSET
    """ `true` giảm giá sau khi tính thuế, `false` giảm trước thuế """





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_order_item_request import UpdateOrderItemRequest # noqa: PLC0415
        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        assigned_to: None | str | Unset
        if isinstance(self.assigned_to, Unset):
            assigned_to = UNSET
        elif isinstance(self.assigned_to, UUID):
            assigned_to = str(self.assigned_to)
        else:
            assigned_to = self.assigned_to

        payment_method: None | str | Unset
        if isinstance(self.payment_method, Unset):
            payment_method = UNSET
        else:
            payment_method = self.payment_method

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

        vat_percent: float | None | Unset
        if isinstance(self.vat_percent, Unset):
            vat_percent = UNSET
        else:
            vat_percent = self.vat_percent

        vat_included: bool | None | Unset
        if isinstance(self.vat_included, Unset):
            vat_included = UNSET
        else:
            vat_included = self.vat_included

        vat_mode: None | str | Unset
        if isinstance(self.vat_mode, Unset):
            vat_mode = UNSET
        else:
            vat_mode = self.vat_mode

        discount_after_vat: bool | None | Unset
        if isinstance(self.discount_after_vat, Unset):
            discount_after_vat = UNSET
        else:
            discount_after_vat = self.discount_after_vat


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if notes is not UNSET:
            field_dict["notes"] = notes
        if assigned_to is not UNSET:
            field_dict["assignedTo"] = assigned_to
        if payment_method is not UNSET:
            field_dict["paymentMethod"] = payment_method
        if items is not UNSET:
            field_dict["items"] = items
        if discount_type is not UNSET:
            field_dict["discountType"] = discount_type
        if discount_value is not UNSET:
            field_dict["discountValue"] = discount_value
        if vat_percent is not UNSET:
            field_dict["vatPercent"] = vat_percent
        if vat_included is not UNSET:
            field_dict["vatIncluded"] = vat_included
        if vat_mode is not UNSET:
            field_dict["vatMode"] = vat_mode
        if discount_after_vat is not UNSET:
            field_dict["discountAfterVat"] = discount_after_vat

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_order_item_request import UpdateOrderItemRequest # noqa: PLC0415
        d = dict(src_dict)
        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        def _parse_assigned_to(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                assigned_to_type_0 = UUID(data)



                return assigned_to_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        assigned_to = _parse_assigned_to(d.pop("assignedTo", UNSET))


        def _parse_payment_method(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payment_method = _parse_payment_method(d.pop("paymentMethod", UNSET))


        def _parse_items(data: object) -> list[UpdateOrderItemRequest] | None | Unset:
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
                    items_type_0_item = UpdateOrderItemRequest.from_dict(items_type_0_item_data)



                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UpdateOrderItemRequest] | None | Unset, data)

        items = _parse_items(d.pop("items", UNSET))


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


        def _parse_vat_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        vat_percent = _parse_vat_percent(d.pop("vatPercent", UNSET))


        def _parse_vat_included(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        vat_included = _parse_vat_included(d.pop("vatIncluded", UNSET))


        def _parse_vat_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vat_mode = _parse_vat_mode(d.pop("vatMode", UNSET))


        def _parse_discount_after_vat(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        discount_after_vat = _parse_discount_after_vat(d.pop("discountAfterVat", UNSET))


        update_order_request = cls(
            notes=notes,
            assigned_to=assigned_to,
            payment_method=payment_method,
            items=items,
            discount_type=discount_type,
            discount_value=discount_value,
            vat_percent=vat_percent,
            vat_included=vat_included,
            vat_mode=vat_mode,
            discount_after_vat=discount_after_vat,
        )

        return update_order_request

