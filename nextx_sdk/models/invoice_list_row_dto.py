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

if TYPE_CHECKING:
  from ..models.due_part import DuePart





T = TypeVar("T", bound="InvoiceListRowDto")



@_attrs_define
class InvoiceListRowDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    number: None | str | Unset = UNSET
    """ Số """
    template_code: None | str | Unset = UNSET
    """ Mã mẫu """
    series: None | str | Unset = UNSET
    """ Ký hiệu """
    invoice_date: datetime.date | Unset = UNSET
    """ Ngày hoá đơn """
    posting_date: datetime.date | Unset = UNSET
    """ Ngày hạch toán """
    due_date: datetime.date | None | Unset = UNSET
    """ Ngày đến hạn """
    object_id: UUID | Unset = UNSET
    """ Id đối tượng công nợ """
    object_code: None | str | Unset = UNSET
    """ Mã đối tượng """
    object_name: None | str | Unset = UNSET
    """ Tên đối tượng """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    payment_mode: None | str | Unset = UNSET
    """ Hình thức thanh toán """
    subtotal: float | Unset = UNSET
    """ Tạm tính, VND """
    discount_total: float | Unset = UNSET
    """ Tổng giảm giá, VND """
    vat_total: float | Unset = UNSET
    """ Tổng thuế GTGT, VND """
    total: float | Unset = UNSET
    """ Tổng cộng """
    paid: float | Unset = UNSET
    """ Đã trả, VND """
    open_: float | Unset = UNSET
    """ Số đang mở """
    overdue: bool | Unset = UNSET
    """ `true` chỉ lấy mục quá hạn """
    seller_tax_code: None | str | Unset = UNSET
    """ Mã số thuế bên bán """
    source: None | str | Unset = UNSET
    """ Nguồn """
    attachment_count: int | Unset = UNSET
    """ Số tệp đính kèm """
    due_parts: list[DuePart] | None | Unset = UNSET
    """ Các kỳ phải trả """
    overdue_amount: float | Unset = UNSET
    """ Số tiền quá hạn, VND """
    amount_due: float | Unset = UNSET
    """ Số tiền phải trả, VND """
    voucher_id: None | Unset | UUID = UNSET
    """ Id chứng từ """





    def to_dict(self) -> dict[str, Any]:
        from ..models.due_part import DuePart # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        number: None | str | Unset
        if isinstance(self.number, Unset):
            number = UNSET
        else:
            number = self.number

        template_code: None | str | Unset
        if isinstance(self.template_code, Unset):
            template_code = UNSET
        else:
            template_code = self.template_code

        series: None | str | Unset
        if isinstance(self.series, Unset):
            series = UNSET
        else:
            series = self.series

        invoice_date: str | Unset = UNSET
        if not isinstance(self.invoice_date, Unset):
            invoice_date = self.invoice_date.isoformat()

        posting_date: str | Unset = UNSET
        if not isinstance(self.posting_date, Unset):
            posting_date = self.posting_date.isoformat()

        due_date: None | str | Unset
        if isinstance(self.due_date, Unset):
            due_date = UNSET
        elif isinstance(self.due_date, datetime.date):
            due_date = self.due_date.isoformat()
        else:
            due_date = self.due_date

        object_id: str | Unset = UNSET
        if not isinstance(self.object_id, Unset):
            object_id = str(self.object_id)

        object_code: None | str | Unset
        if isinstance(self.object_code, Unset):
            object_code = UNSET
        else:
            object_code = self.object_code

        object_name: None | str | Unset
        if isinstance(self.object_name, Unset):
            object_name = UNSET
        else:
            object_name = self.object_name

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        payment_mode: None | str | Unset
        if isinstance(self.payment_mode, Unset):
            payment_mode = UNSET
        else:
            payment_mode = self.payment_mode

        subtotal = self.subtotal

        discount_total = self.discount_total

        vat_total = self.vat_total

        total = self.total

        paid = self.paid

        open_ = self.open_

        overdue = self.overdue

        seller_tax_code: None | str | Unset
        if isinstance(self.seller_tax_code, Unset):
            seller_tax_code = UNSET
        else:
            seller_tax_code = self.seller_tax_code

        source: None | str | Unset
        if isinstance(self.source, Unset):
            source = UNSET
        else:
            source = self.source

        attachment_count = self.attachment_count

        due_parts: list[dict[str, Any]] | None | Unset
        if isinstance(self.due_parts, Unset):
            due_parts = UNSET
        elif isinstance(self.due_parts, list):
            due_parts = []
            for due_parts_type_0_item_data in self.due_parts:
                due_parts_type_0_item = due_parts_type_0_item_data.to_dict()
                due_parts.append(due_parts_type_0_item)


        else:
            due_parts = self.due_parts

        overdue_amount = self.overdue_amount

        amount_due = self.amount_due

        voucher_id: None | str | Unset
        if isinstance(self.voucher_id, Unset):
            voucher_id = UNSET
        elif isinstance(self.voucher_id, UUID):
            voucher_id = str(self.voucher_id)
        else:
            voucher_id = self.voucher_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if number is not UNSET:
            field_dict["number"] = number
        if template_code is not UNSET:
            field_dict["templateCode"] = template_code
        if series is not UNSET:
            field_dict["series"] = series
        if invoice_date is not UNSET:
            field_dict["invoiceDate"] = invoice_date
        if posting_date is not UNSET:
            field_dict["postingDate"] = posting_date
        if due_date is not UNSET:
            field_dict["dueDate"] = due_date
        if object_id is not UNSET:
            field_dict["objectId"] = object_id
        if object_code is not UNSET:
            field_dict["objectCode"] = object_code
        if object_name is not UNSET:
            field_dict["objectName"] = object_name
        if status is not UNSET:
            field_dict["status"] = status
        if payment_mode is not UNSET:
            field_dict["paymentMode"] = payment_mode
        if subtotal is not UNSET:
            field_dict["subtotal"] = subtotal
        if discount_total is not UNSET:
            field_dict["discountTotal"] = discount_total
        if vat_total is not UNSET:
            field_dict["vatTotal"] = vat_total
        if total is not UNSET:
            field_dict["total"] = total
        if paid is not UNSET:
            field_dict["paid"] = paid
        if open_ is not UNSET:
            field_dict["open"] = open_
        if overdue is not UNSET:
            field_dict["overdue"] = overdue
        if seller_tax_code is not UNSET:
            field_dict["sellerTaxCode"] = seller_tax_code
        if source is not UNSET:
            field_dict["source"] = source
        if attachment_count is not UNSET:
            field_dict["attachmentCount"] = attachment_count
        if due_parts is not UNSET:
            field_dict["dueParts"] = due_parts
        if overdue_amount is not UNSET:
            field_dict["overdueAmount"] = overdue_amount
        if amount_due is not UNSET:
            field_dict["amountDue"] = amount_due
        if voucher_id is not UNSET:
            field_dict["voucherId"] = voucher_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.due_part import DuePart # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        number = _parse_number(d.pop("number", UNSET))


        def _parse_template_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        template_code = _parse_template_code(d.pop("templateCode", UNSET))


        def _parse_series(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        series = _parse_series(d.pop("series", UNSET))


        _invoice_date = d.pop("invoiceDate", UNSET)
        invoice_date: datetime.date | Unset
        if isinstance(_invoice_date,  Unset):
            invoice_date = UNSET
        else:
            invoice_date = datetime.date.fromisoformat(_invoice_date)




        _posting_date = d.pop("postingDate", UNSET)
        posting_date: datetime.date | Unset
        if isinstance(_posting_date,  Unset):
            posting_date = UNSET
        else:
            posting_date = datetime.date.fromisoformat(_posting_date)




        def _parse_due_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                due_date_type_0 = datetime.date.fromisoformat(data)



                return due_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        due_date = _parse_due_date(d.pop("dueDate", UNSET))


        _object_id = d.pop("objectId", UNSET)
        object_id: UUID | Unset
        if isinstance(_object_id,  Unset):
            object_id = UNSET
        else:
            object_id = UUID(_object_id)




        def _parse_object_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        object_code = _parse_object_code(d.pop("objectCode", UNSET))


        def _parse_object_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        object_name = _parse_object_name(d.pop("objectName", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_payment_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payment_mode = _parse_payment_mode(d.pop("paymentMode", UNSET))


        subtotal = d.pop("subtotal", UNSET)

        discount_total = d.pop("discountTotal", UNSET)

        vat_total = d.pop("vatTotal", UNSET)

        total = d.pop("total", UNSET)

        paid = d.pop("paid", UNSET)

        open_ = d.pop("open", UNSET)

        overdue = d.pop("overdue", UNSET)

        def _parse_seller_tax_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        seller_tax_code = _parse_seller_tax_code(d.pop("sellerTaxCode", UNSET))


        def _parse_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source = _parse_source(d.pop("source", UNSET))


        attachment_count = d.pop("attachmentCount", UNSET)

        def _parse_due_parts(data: object) -> list[DuePart] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                due_parts_type_0 = []
                _due_parts_type_0 = data
                for due_parts_type_0_item_data in (_due_parts_type_0):
                    due_parts_type_0_item = DuePart.from_dict(due_parts_type_0_item_data)



                    due_parts_type_0.append(due_parts_type_0_item)

                return due_parts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DuePart] | None | Unset, data)

        due_parts = _parse_due_parts(d.pop("dueParts", UNSET))


        overdue_amount = d.pop("overdueAmount", UNSET)

        amount_due = d.pop("amountDue", UNSET)

        def _parse_voucher_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                voucher_id_type_0 = UUID(data)



                return voucher_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        voucher_id = _parse_voucher_id(d.pop("voucherId", UNSET))


        invoice_list_row_dto = cls(
            id=id,
            number=number,
            template_code=template_code,
            series=series,
            invoice_date=invoice_date,
            posting_date=posting_date,
            due_date=due_date,
            object_id=object_id,
            object_code=object_code,
            object_name=object_name,
            status=status,
            payment_mode=payment_mode,
            subtotal=subtotal,
            discount_total=discount_total,
            vat_total=vat_total,
            total=total,
            paid=paid,
            open_=open_,
            overdue=overdue,
            seller_tax_code=seller_tax_code,
            source=source,
            attachment_count=attachment_count,
            due_parts=due_parts,
            overdue_amount=overdue_amount,
            amount_due=amount_due,
            voucher_id=voucher_id,
        )

        return invoice_list_row_dto

