from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="PromotionOrderSummaryDto")



@_attrs_define
class PromotionOrderSummaryDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    code: None | str | Unset = UNSET
    """ Mã """
    order_type: None | str | Unset = UNSET
    """ Loại đơn, ví dụ `SALE` đơn bán, `PRE_ORDER` đơn đặt """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    total: float | Unset = UNSET
    """ Tổng tiền đơn hàng, VND """
    discount_amount: float | Unset = UNSET
    """ Tiền giảm giá, VND """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    promotion_name: None | str | Unset = UNSET
    """ Tên khuyến mãi """
    promotion_code: None | str | Unset = UNSET
    """ Mã khuyến mãi """
    customer_name: None | str | Unset = UNSET
    """ Tên khách hàng """
    subtotal: float | None | Unset = UNSET
    """ Tạm tính, VND """
    order_discount_amount: float | None | Unset = UNSET
    """ Tiền giảm cả đơn, VND """
    tax_amount: float | None | Unset = UNSET
    """ Tiền thuế, VND """
    shipping_fee: float | None | Unset = UNSET
    """ Phí giao hàng, VND """
    paid_amount: float | None | Unset = UNSET
    """ Số tiền đã trả, VND """
    debt_amount: float | None | Unset = UNSET
    """ Số tiền còn nợ, VND """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        order_type: None | str | Unset
        if isinstance(self.order_type, Unset):
            order_type = UNSET
        else:
            order_type = self.order_type

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        total = self.total

        discount_amount = self.discount_amount

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        promotion_name: None | str | Unset
        if isinstance(self.promotion_name, Unset):
            promotion_name = UNSET
        else:
            promotion_name = self.promotion_name

        promotion_code: None | str | Unset
        if isinstance(self.promotion_code, Unset):
            promotion_code = UNSET
        else:
            promotion_code = self.promotion_code

        customer_name: None | str | Unset
        if isinstance(self.customer_name, Unset):
            customer_name = UNSET
        else:
            customer_name = self.customer_name

        subtotal: float | None | Unset
        if isinstance(self.subtotal, Unset):
            subtotal = UNSET
        else:
            subtotal = self.subtotal

        order_discount_amount: float | None | Unset
        if isinstance(self.order_discount_amount, Unset):
            order_discount_amount = UNSET
        else:
            order_discount_amount = self.order_discount_amount

        tax_amount: float | None | Unset
        if isinstance(self.tax_amount, Unset):
            tax_amount = UNSET
        else:
            tax_amount = self.tax_amount

        shipping_fee: float | None | Unset
        if isinstance(self.shipping_fee, Unset):
            shipping_fee = UNSET
        else:
            shipping_fee = self.shipping_fee

        paid_amount: float | None | Unset
        if isinstance(self.paid_amount, Unset):
            paid_amount = UNSET
        else:
            paid_amount = self.paid_amount

        debt_amount: float | None | Unset
        if isinstance(self.debt_amount, Unset):
            debt_amount = UNSET
        else:
            debt_amount = self.debt_amount


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if code is not UNSET:
            field_dict["code"] = code
        if order_type is not UNSET:
            field_dict["orderType"] = order_type
        if status is not UNSET:
            field_dict["status"] = status
        if total is not UNSET:
            field_dict["total"] = total
        if discount_amount is not UNSET:
            field_dict["discountAmount"] = discount_amount
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if promotion_name is not UNSET:
            field_dict["promotionName"] = promotion_name
        if promotion_code is not UNSET:
            field_dict["promotionCode"] = promotion_code
        if customer_name is not UNSET:
            field_dict["customerName"] = customer_name
        if subtotal is not UNSET:
            field_dict["subtotal"] = subtotal
        if order_discount_amount is not UNSET:
            field_dict["orderDiscountAmount"] = order_discount_amount
        if tax_amount is not UNSET:
            field_dict["taxAmount"] = tax_amount
        if shipping_fee is not UNSET:
            field_dict["shippingFee"] = shipping_fee
        if paid_amount is not UNSET:
            field_dict["paidAmount"] = paid_amount
        if debt_amount is not UNSET:
            field_dict["debtAmount"] = debt_amount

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




        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        def _parse_order_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        order_type = _parse_order_type(d.pop("orderType", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        total = d.pop("total", UNSET)

        discount_amount = d.pop("discountAmount", UNSET)

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        def _parse_promotion_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        promotion_name = _parse_promotion_name(d.pop("promotionName", UNSET))


        def _parse_promotion_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        promotion_code = _parse_promotion_code(d.pop("promotionCode", UNSET))


        def _parse_customer_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        customer_name = _parse_customer_name(d.pop("customerName", UNSET))


        def _parse_subtotal(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        subtotal = _parse_subtotal(d.pop("subtotal", UNSET))


        def _parse_order_discount_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        order_discount_amount = _parse_order_discount_amount(d.pop("orderDiscountAmount", UNSET))


        def _parse_tax_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        tax_amount = _parse_tax_amount(d.pop("taxAmount", UNSET))


        def _parse_shipping_fee(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        shipping_fee = _parse_shipping_fee(d.pop("shippingFee", UNSET))


        def _parse_paid_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        paid_amount = _parse_paid_amount(d.pop("paidAmount", UNSET))


        def _parse_debt_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        debt_amount = _parse_debt_amount(d.pop("debtAmount", UNSET))


        promotion_order_summary_dto = cls(
            id=id,
            code=code,
            order_type=order_type,
            status=status,
            total=total,
            discount_amount=discount_amount,
            created_at=created_at,
            promotion_name=promotion_name,
            promotion_code=promotion_code,
            customer_name=customer_name,
            subtotal=subtotal,
            order_discount_amount=order_discount_amount,
            tax_amount=tax_amount,
            shipping_fee=shipping_fee,
            paid_amount=paid_amount,
            debt_amount=debt_amount,
        )

        return promotion_order_summary_dto

