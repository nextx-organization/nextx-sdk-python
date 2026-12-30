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
  from ..models.order_item_input import OrderItemInput





T = TypeVar("T", bound="CreateOrderRequest")



@_attrs_define
class CreateOrderRequest:
    

    outlet_id: UUID
    """ Id điểm bán """
    items: list[OrderItemInput] | None
    """ Danh sách các dòng """
    payment_method: None | str | Unset = UNSET
    """ Cách thanh toán """
    shipping_address: None | str | Unset = UNSET
    """ Địa chỉ giao hàng """
    applied_tp_ids: list[UUID] | None | Unset = UNSET
    """ Id các chương trình khuyến mãi thương mại áp cho đơn """
    notes: None | str | Unset = UNSET
    """ Ghi chú """
    discount_type: None | str | Unset = UNSET
    """ Kiểu giảm giá: `PERCENT` theo %, `AMOUNT` theo số tiền """
    discount_value: float | None | Unset = UNSET
    """ Mức giảm, hiểu theo `discountType` """
    vat_percent: float | None | Unset = UNSET
    """ Thuế suất GTGT, % """
    vat_included: bool | None | Unset = UNSET
    """ Giá đã gồm thuế GTGT """
    assigned_to: None | Unset | UUID = UNSET
    """ Id người phụ trách """
    branch_id: None | Unset | UUID = UNSET
    """ Id chi nhánh. Bắt buộc khi điểm bán và nhân viên đều chưa gắn chi nhánh. """
    order_type: None | str | Unset = UNSET
    """ Loại đơn, ví dụ `SALE` đơn bán, `PRE_ORDER` đơn đặt """
    vat_mode: None | str | Unset = UNSET
    """ Cách tính thuế: `per_product` theo từng hàng, `per_order` cho cả đơn """
    checkin_id: None | Unset | UUID = UNSET
    """ Id lượt vào hoặc lượt ghé điểm bán """
    discount_after_vat: bool | None | Unset = UNSET
    """ `true` giảm giá sau khi tính thuế, `false` giảm trước thuế """





    def to_dict(self) -> dict[str, Any]:
        from ..models.order_item_input import OrderItemInput # noqa: PLC0415
        outlet_id = str(self.outlet_id)

        items: list[dict[str, Any]] | None
        if isinstance(self.items, list):
            items = []
            for items_type_0_item_data in self.items:
                items_type_0_item = items_type_0_item_data.to_dict()
                items.append(items_type_0_item)


        else:
            items = self.items

        payment_method: None | str | Unset
        if isinstance(self.payment_method, Unset):
            payment_method = UNSET
        else:
            payment_method = self.payment_method

        shipping_address: None | str | Unset
        if isinstance(self.shipping_address, Unset):
            shipping_address = UNSET
        else:
            shipping_address = self.shipping_address

        applied_tp_ids: list[str] | None | Unset
        if isinstance(self.applied_tp_ids, Unset):
            applied_tp_ids = UNSET
        elif isinstance(self.applied_tp_ids, list):
            applied_tp_ids = []
            for applied_tp_ids_type_0_item_data in self.applied_tp_ids:
                applied_tp_ids_type_0_item = str(applied_tp_ids_type_0_item_data)
                applied_tp_ids.append(applied_tp_ids_type_0_item)


        else:
            applied_tp_ids = self.applied_tp_ids

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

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

        assigned_to: None | str | Unset
        if isinstance(self.assigned_to, Unset):
            assigned_to = UNSET
        elif isinstance(self.assigned_to, UUID):
            assigned_to = str(self.assigned_to)
        else:
            assigned_to = self.assigned_to

        branch_id: None | str | Unset
        if isinstance(self.branch_id, Unset):
            branch_id = UNSET
        elif isinstance(self.branch_id, UUID):
            branch_id = str(self.branch_id)
        else:
            branch_id = self.branch_id

        order_type: None | str | Unset
        if isinstance(self.order_type, Unset):
            order_type = UNSET
        else:
            order_type = self.order_type

        vat_mode: None | str | Unset
        if isinstance(self.vat_mode, Unset):
            vat_mode = UNSET
        else:
            vat_mode = self.vat_mode

        checkin_id: None | str | Unset
        if isinstance(self.checkin_id, Unset):
            checkin_id = UNSET
        elif isinstance(self.checkin_id, UUID):
            checkin_id = str(self.checkin_id)
        else:
            checkin_id = self.checkin_id

        discount_after_vat: bool | None | Unset
        if isinstance(self.discount_after_vat, Unset):
            discount_after_vat = UNSET
        else:
            discount_after_vat = self.discount_after_vat


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "outletId": outlet_id,
            "items": items,
        })
        if payment_method is not UNSET:
            field_dict["paymentMethod"] = payment_method
        if shipping_address is not UNSET:
            field_dict["shippingAddress"] = shipping_address
        if applied_tp_ids is not UNSET:
            field_dict["appliedTpIds"] = applied_tp_ids
        if notes is not UNSET:
            field_dict["notes"] = notes
        if discount_type is not UNSET:
            field_dict["discountType"] = discount_type
        if discount_value is not UNSET:
            field_dict["discountValue"] = discount_value
        if vat_percent is not UNSET:
            field_dict["vatPercent"] = vat_percent
        if vat_included is not UNSET:
            field_dict["vatIncluded"] = vat_included
        if assigned_to is not UNSET:
            field_dict["assignedTo"] = assigned_to
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if order_type is not UNSET:
            field_dict["orderType"] = order_type
        if vat_mode is not UNSET:
            field_dict["vatMode"] = vat_mode
        if checkin_id is not UNSET:
            field_dict["checkinId"] = checkin_id
        if discount_after_vat is not UNSET:
            field_dict["discountAfterVat"] = discount_after_vat

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.order_item_input import OrderItemInput # noqa: PLC0415
        d = dict(src_dict)
        outlet_id = UUID(d.pop("outletId"))




        def _parse_items(data: object) -> list[OrderItemInput] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                items_type_0 = []
                _items_type_0 = data
                for items_type_0_item_data in (_items_type_0):
                    items_type_0_item = OrderItemInput.from_dict(items_type_0_item_data)



                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[OrderItemInput] | None, data)

        items = _parse_items(d.pop("items"))


        def _parse_payment_method(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payment_method = _parse_payment_method(d.pop("paymentMethod", UNSET))


        def _parse_shipping_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        shipping_address = _parse_shipping_address(d.pop("shippingAddress", UNSET))


        def _parse_applied_tp_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                applied_tp_ids_type_0 = []
                _applied_tp_ids_type_0 = data
                for applied_tp_ids_type_0_item_data in (_applied_tp_ids_type_0):
                    applied_tp_ids_type_0_item = UUID(applied_tp_ids_type_0_item_data)



                    applied_tp_ids_type_0.append(applied_tp_ids_type_0_item)

                return applied_tp_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        applied_tp_ids = _parse_applied_tp_ids(d.pop("appliedTpIds", UNSET))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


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


        def _parse_branch_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                branch_id_type_0 = UUID(data)



                return branch_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        branch_id = _parse_branch_id(d.pop("branchId", UNSET))


        def _parse_order_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        order_type = _parse_order_type(d.pop("orderType", UNSET))


        def _parse_vat_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vat_mode = _parse_vat_mode(d.pop("vatMode", UNSET))


        def _parse_checkin_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                checkin_id_type_0 = UUID(data)



                return checkin_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        checkin_id = _parse_checkin_id(d.pop("checkinId", UNSET))


        def _parse_discount_after_vat(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        discount_after_vat = _parse_discount_after_vat(d.pop("discountAfterVat", UNSET))


        create_order_request = cls(
            outlet_id=outlet_id,
            items=items,
            payment_method=payment_method,
            shipping_address=shipping_address,
            applied_tp_ids=applied_tp_ids,
            notes=notes,
            discount_type=discount_type,
            discount_value=discount_value,
            vat_percent=vat_percent,
            vat_included=vat_included,
            assigned_to=assigned_to,
            branch_id=branch_id,
            order_type=order_type,
            vat_mode=vat_mode,
            checkin_id=checkin_id,
            discount_after_vat=discount_after_vat,
        )

        return create_order_request

