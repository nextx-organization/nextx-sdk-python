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






T = TypeVar("T", bound="PoReceiptSummaryDto")



@_attrs_define
class PoReceiptSummaryDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    code: None | str | Unset = UNSET
    """ Mã """
    receipt_date: datetime.date | Unset = UNSET
    """ Ngày nhập hàng """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    grand_total: float | Unset = UNSET
    """ Tổng thanh toán, VND """
    paid_amount: float | Unset = UNSET
    """ Số tiền đã trả, VND """
    deduct_from_po: float | Unset = UNSET
    """ Tiền trả trước ở đơn mua được trừ vào phiếu nhập, VND """
    payment_status: None | str | Unset = UNSET
    """ Tình trạng thanh toán: `UNPAID` chưa trả, `PARTIAL` một phần, `PAID` đủ """
    payment_due_date: datetime.date | None | Unset = UNSET
    """ Hạn thanh toán """
    supplier_invoice_no: None | str | Unset = UNSET
    """ Số hoá đơn của nhà cung cấp """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        receipt_date: str | Unset = UNSET
        if not isinstance(self.receipt_date, Unset):
            receipt_date = self.receipt_date.isoformat()

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        grand_total = self.grand_total

        paid_amount = self.paid_amount

        deduct_from_po = self.deduct_from_po

        payment_status: None | str | Unset
        if isinstance(self.payment_status, Unset):
            payment_status = UNSET
        else:
            payment_status = self.payment_status

        payment_due_date: None | str | Unset
        if isinstance(self.payment_due_date, Unset):
            payment_due_date = UNSET
        elif isinstance(self.payment_due_date, datetime.date):
            payment_due_date = self.payment_due_date.isoformat()
        else:
            payment_due_date = self.payment_due_date

        supplier_invoice_no: None | str | Unset
        if isinstance(self.supplier_invoice_no, Unset):
            supplier_invoice_no = UNSET
        else:
            supplier_invoice_no = self.supplier_invoice_no


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if code is not UNSET:
            field_dict["code"] = code
        if receipt_date is not UNSET:
            field_dict["receiptDate"] = receipt_date
        if status is not UNSET:
            field_dict["status"] = status
        if grand_total is not UNSET:
            field_dict["grandTotal"] = grand_total
        if paid_amount is not UNSET:
            field_dict["paidAmount"] = paid_amount
        if deduct_from_po is not UNSET:
            field_dict["deductFromPo"] = deduct_from_po
        if payment_status is not UNSET:
            field_dict["paymentStatus"] = payment_status
        if payment_due_date is not UNSET:
            field_dict["paymentDueDate"] = payment_due_date
        if supplier_invoice_no is not UNSET:
            field_dict["supplierInvoiceNo"] = supplier_invoice_no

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


        _receipt_date = d.pop("receiptDate", UNSET)
        receipt_date: datetime.date | Unset
        if isinstance(_receipt_date,  Unset):
            receipt_date = UNSET
        else:
            receipt_date = datetime.date.fromisoformat(_receipt_date)




        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        grand_total = d.pop("grandTotal", UNSET)

        paid_amount = d.pop("paidAmount", UNSET)

        deduct_from_po = d.pop("deductFromPo", UNSET)

        def _parse_payment_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payment_status = _parse_payment_status(d.pop("paymentStatus", UNSET))


        def _parse_payment_due_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                payment_due_date_type_0 = datetime.date.fromisoformat(data)



                return payment_due_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        payment_due_date = _parse_payment_due_date(d.pop("paymentDueDate", UNSET))


        def _parse_supplier_invoice_no(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        supplier_invoice_no = _parse_supplier_invoice_no(d.pop("supplierInvoiceNo", UNSET))


        po_receipt_summary_dto = cls(
            id=id,
            code=code,
            receipt_date=receipt_date,
            status=status,
            grand_total=grand_total,
            paid_amount=paid_amount,
            deduct_from_po=deduct_from_po,
            payment_status=payment_status,
            payment_due_date=payment_due_date,
            supplier_invoice_no=supplier_invoice_no,
        )

        return po_receipt_summary_dto

