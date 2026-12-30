from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="RecordOrderPaymentResultDto")



@_attrs_define
class RecordOrderPaymentResultDto:
    

    payment_id: UUID | Unset = UNSET
    """ Id thanh toán """
    remaining_amount: float | Unset = UNSET
    """ Số tiền còn lại, VND """
    order_status: None | str | Unset = UNSET
    """ Trạng thái đơn """
    paid_amount: float | Unset = UNSET
    """ Số tiền đã trả, VND """





    def to_dict(self) -> dict[str, Any]:
        payment_id: str | Unset = UNSET
        if not isinstance(self.payment_id, Unset):
            payment_id = str(self.payment_id)

        remaining_amount = self.remaining_amount

        order_status: None | str | Unset
        if isinstance(self.order_status, Unset):
            order_status = UNSET
        else:
            order_status = self.order_status

        paid_amount = self.paid_amount


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if payment_id is not UNSET:
            field_dict["paymentId"] = payment_id
        if remaining_amount is not UNSET:
            field_dict["remainingAmount"] = remaining_amount
        if order_status is not UNSET:
            field_dict["orderStatus"] = order_status
        if paid_amount is not UNSET:
            field_dict["paidAmount"] = paid_amount

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _payment_id = d.pop("paymentId", UNSET)
        payment_id: UUID | Unset
        if isinstance(_payment_id,  Unset):
            payment_id = UNSET
        else:
            payment_id = UUID(_payment_id)




        remaining_amount = d.pop("remainingAmount", UNSET)

        def _parse_order_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        order_status = _parse_order_status(d.pop("orderStatus", UNSET))


        paid_amount = d.pop("paidAmount", UNSET)

        record_order_payment_result_dto = cls(
            payment_id=payment_id,
            remaining_amount=remaining_amount,
            order_status=order_status,
            paid_amount=paid_amount,
        )

        return record_order_payment_result_dto

