from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.pro_shop_payment_method_amount_dto import ProShopPaymentMethodAmountDto





T = TypeVar("T", bound="ProShopOrdersSummaryDto")



@_attrs_define
class ProShopOrdersSummaryDto:
    

    count: int | Unset = UNSET
    """ Số lượng """
    subtotal: int | Unset = UNSET
    """ Tạm tính, VND """
    discount_amount: int | Unset = UNSET
    """ Tiền giảm giá, VND """
    vat_amount: int | Unset = UNSET
    """ Tiền thuế GTGT, VND """
    total_amount: int | Unset = UNSET
    """ Tổng tiền, VND """
    paid_amount: int | Unset = UNSET
    """ Số tiền đã trả, VND """
    outstanding_amount: int | Unset = UNSET
    """ Số tiền còn thiếu, VND """
    returned_amount: int | Unset = UNSET
    """ Tiền hàng đã trả lại, VND """
    by_payment_method: list[ProShopPaymentMethodAmountDto] | None | Unset = UNSET
    """ Chia theo hình thức thanh toán """





    def to_dict(self) -> dict[str, Any]:
        from ..models.pro_shop_payment_method_amount_dto import ProShopPaymentMethodAmountDto # noqa: PLC0415
        count = self.count

        subtotal = self.subtotal

        discount_amount = self.discount_amount

        vat_amount = self.vat_amount

        total_amount = self.total_amount

        paid_amount = self.paid_amount

        outstanding_amount = self.outstanding_amount

        returned_amount = self.returned_amount

        by_payment_method: list[dict[str, Any]] | None | Unset
        if isinstance(self.by_payment_method, Unset):
            by_payment_method = UNSET
        elif isinstance(self.by_payment_method, list):
            by_payment_method = []
            for by_payment_method_type_0_item_data in self.by_payment_method:
                by_payment_method_type_0_item = by_payment_method_type_0_item_data.to_dict()
                by_payment_method.append(by_payment_method_type_0_item)


        else:
            by_payment_method = self.by_payment_method


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if count is not UNSET:
            field_dict["count"] = count
        if subtotal is not UNSET:
            field_dict["subtotal"] = subtotal
        if discount_amount is not UNSET:
            field_dict["discountAmount"] = discount_amount
        if vat_amount is not UNSET:
            field_dict["vatAmount"] = vat_amount
        if total_amount is not UNSET:
            field_dict["totalAmount"] = total_amount
        if paid_amount is not UNSET:
            field_dict["paidAmount"] = paid_amount
        if outstanding_amount is not UNSET:
            field_dict["outstandingAmount"] = outstanding_amount
        if returned_amount is not UNSET:
            field_dict["returnedAmount"] = returned_amount
        if by_payment_method is not UNSET:
            field_dict["byPaymentMethod"] = by_payment_method

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pro_shop_payment_method_amount_dto import ProShopPaymentMethodAmountDto # noqa: PLC0415
        d = dict(src_dict)
        count = d.pop("count", UNSET)

        subtotal = d.pop("subtotal", UNSET)

        discount_amount = d.pop("discountAmount", UNSET)

        vat_amount = d.pop("vatAmount", UNSET)

        total_amount = d.pop("totalAmount", UNSET)

        paid_amount = d.pop("paidAmount", UNSET)

        outstanding_amount = d.pop("outstandingAmount", UNSET)

        returned_amount = d.pop("returnedAmount", UNSET)

        def _parse_by_payment_method(data: object) -> list[ProShopPaymentMethodAmountDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                by_payment_method_type_0 = []
                _by_payment_method_type_0 = data
                for by_payment_method_type_0_item_data in (_by_payment_method_type_0):
                    by_payment_method_type_0_item = ProShopPaymentMethodAmountDto.from_dict(by_payment_method_type_0_item_data)



                    by_payment_method_type_0.append(by_payment_method_type_0_item)

                return by_payment_method_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ProShopPaymentMethodAmountDto] | None | Unset, data)

        by_payment_method = _parse_by_payment_method(d.pop("byPaymentMethod", UNSET))


        pro_shop_orders_summary_dto = cls(
            count=count,
            subtotal=subtotal,
            discount_amount=discount_amount,
            vat_amount=vat_amount,
            total_amount=total_amount,
            paid_amount=paid_amount,
            outstanding_amount=outstanding_amount,
            returned_amount=returned_amount,
            by_payment_method=by_payment_method,
        )

        return pro_shop_orders_summary_dto

