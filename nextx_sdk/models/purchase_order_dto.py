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
  from ..models.payment_row_dto import PaymentRowDto
  from ..models.purchase_order_line_dto import PurchaseOrderLineDto





T = TypeVar("T", bound="PurchaseOrderDto")



@_attrs_define
class PurchaseOrderDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    code: None | str | Unset = UNSET
    """ Mã """
    supplier_id: UUID | Unset = UNSET
    """ Id nhà cung cấp """
    supplier_name: None | str | Unset = UNSET
    """ Tên nhà cung cấp """
    supplier_code: None | str | Unset = UNSET
    """ Mã nhà cung cấp """
    branch_id: UUID | Unset = UNSET
    """ Id chi nhánh """
    branch_name: None | str | Unset = UNSET
    """ Tên chi nhánh """
    expected_date: datetime.date | None | Unset = UNSET
    """ Ngày dự kiến """
    order_date: datetime.date | None | Unset = UNSET
    """ Ngày đặt hàng """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    total_amount: float | Unset = UNSET
    """ Tổng tiền, VND """
    discount_amount: float | Unset = UNSET
    """ Tiền giảm giá, VND """
    discount_type: None | str | Unset = UNSET
    """ Kiểu giảm giá: `PERCENT` theo %, `AMOUNT` theo số tiền """
    discount_rate: float | None | Unset = UNSET
    """ Tỷ lệ giảm, % """
    payment_terms_days: int | None | Unset = UNSET
    """ Số ngày được nợ """
    payment_method: None | str | Unset = UNSET
    """ Cách thanh toán """
    shipping_fee: float | Unset = UNSET
    """ Phí giao hàng, VND """
    vat_rate: float | None | Unset = UNSET
    """ Thuế suất GTGT, % """
    vat_mode: None | str | Unset = UNSET
    """ Cách tính thuế: `per_product` theo từng hàng, `per_order` cho cả đơn """
    final_amount: float | Unset = UNSET
    """ Số tiền cuối cùng, VND """
    notes: None | str | Unset = UNSET
    """ Ghi chú """
    approved_by: None | Unset | UUID = UNSET
    """ Id người duyệt """
    approved_at: datetime.datetime | None | Unset = UNSET
    """ Duyệt lúc """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    created_by: UUID | Unset = UNSET
    """ Id người tạo """
    created_by_name: None | str | Unset = UNSET
    """ Người tạo """
    lines: list[PurchaseOrderLineDto] | None | Unset = UNSET
    """ Các dòng """
    paid_amount: float | Unset = UNSET
    """ Số tiền đã trả, VND """
    payment_status: None | str | Unset = UNSET
    """ Tình trạng thanh toán: `UNPAID` chưa trả, `PARTIAL` một phần, `PAID` đủ """
    payment_due_date: datetime.date | None | Unset = UNSET
    """ Hạn thanh toán """
    payment_breakdown: list[PaymentRowDto] | None | Unset = UNSET
    """ Chia tiền theo cách trả """
    supplier_email: None | str | Unset = UNSET
    """ Email nhà cung cấp """





    def to_dict(self) -> dict[str, Any]:
        from ..models.payment_row_dto import PaymentRowDto # noqa: PLC0415
        from ..models.purchase_order_line_dto import PurchaseOrderLineDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        supplier_id: str | Unset = UNSET
        if not isinstance(self.supplier_id, Unset):
            supplier_id = str(self.supplier_id)

        supplier_name: None | str | Unset
        if isinstance(self.supplier_name, Unset):
            supplier_name = UNSET
        else:
            supplier_name = self.supplier_name

        supplier_code: None | str | Unset
        if isinstance(self.supplier_code, Unset):
            supplier_code = UNSET
        else:
            supplier_code = self.supplier_code

        branch_id: str | Unset = UNSET
        if not isinstance(self.branch_id, Unset):
            branch_id = str(self.branch_id)

        branch_name: None | str | Unset
        if isinstance(self.branch_name, Unset):
            branch_name = UNSET
        else:
            branch_name = self.branch_name

        expected_date: None | str | Unset
        if isinstance(self.expected_date, Unset):
            expected_date = UNSET
        elif isinstance(self.expected_date, datetime.date):
            expected_date = self.expected_date.isoformat()
        else:
            expected_date = self.expected_date

        order_date: None | str | Unset
        if isinstance(self.order_date, Unset):
            order_date = UNSET
        elif isinstance(self.order_date, datetime.date):
            order_date = self.order_date.isoformat()
        else:
            order_date = self.order_date

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        total_amount = self.total_amount

        discount_amount = self.discount_amount

        discount_type: None | str | Unset
        if isinstance(self.discount_type, Unset):
            discount_type = UNSET
        else:
            discount_type = self.discount_type

        discount_rate: float | None | Unset
        if isinstance(self.discount_rate, Unset):
            discount_rate = UNSET
        else:
            discount_rate = self.discount_rate

        payment_terms_days: int | None | Unset
        if isinstance(self.payment_terms_days, Unset):
            payment_terms_days = UNSET
        else:
            payment_terms_days = self.payment_terms_days

        payment_method: None | str | Unset
        if isinstance(self.payment_method, Unset):
            payment_method = UNSET
        else:
            payment_method = self.payment_method

        shipping_fee = self.shipping_fee

        vat_rate: float | None | Unset
        if isinstance(self.vat_rate, Unset):
            vat_rate = UNSET
        else:
            vat_rate = self.vat_rate

        vat_mode: None | str | Unset
        if isinstance(self.vat_mode, Unset):
            vat_mode = UNSET
        else:
            vat_mode = self.vat_mode

        final_amount = self.final_amount

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        approved_by: None | str | Unset
        if isinstance(self.approved_by, Unset):
            approved_by = UNSET
        elif isinstance(self.approved_by, UUID):
            approved_by = str(self.approved_by)
        else:
            approved_by = self.approved_by

        approved_at: None | str | Unset
        if isinstance(self.approved_at, Unset):
            approved_at = UNSET
        elif isinstance(self.approved_at, datetime.datetime):
            approved_at = self.approved_at.isoformat()
        else:
            approved_at = self.approved_at

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        created_by: str | Unset = UNSET
        if not isinstance(self.created_by, Unset):
            created_by = str(self.created_by)

        created_by_name: None | str | Unset
        if isinstance(self.created_by_name, Unset):
            created_by_name = UNSET
        else:
            created_by_name = self.created_by_name

        lines: list[dict[str, Any]] | None | Unset
        if isinstance(self.lines, Unset):
            lines = UNSET
        elif isinstance(self.lines, list):
            lines = []
            for lines_type_0_item_data in self.lines:
                lines_type_0_item = lines_type_0_item_data.to_dict()
                lines.append(lines_type_0_item)


        else:
            lines = self.lines

        paid_amount = self.paid_amount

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

        payment_breakdown: list[dict[str, Any]] | None | Unset
        if isinstance(self.payment_breakdown, Unset):
            payment_breakdown = UNSET
        elif isinstance(self.payment_breakdown, list):
            payment_breakdown = []
            for payment_breakdown_type_0_item_data in self.payment_breakdown:
                payment_breakdown_type_0_item = payment_breakdown_type_0_item_data.to_dict()
                payment_breakdown.append(payment_breakdown_type_0_item)


        else:
            payment_breakdown = self.payment_breakdown

        supplier_email: None | str | Unset
        if isinstance(self.supplier_email, Unset):
            supplier_email = UNSET
        else:
            supplier_email = self.supplier_email


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if code is not UNSET:
            field_dict["code"] = code
        if supplier_id is not UNSET:
            field_dict["supplierId"] = supplier_id
        if supplier_name is not UNSET:
            field_dict["supplierName"] = supplier_name
        if supplier_code is not UNSET:
            field_dict["supplierCode"] = supplier_code
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if branch_name is not UNSET:
            field_dict["branchName"] = branch_name
        if expected_date is not UNSET:
            field_dict["expectedDate"] = expected_date
        if order_date is not UNSET:
            field_dict["orderDate"] = order_date
        if status is not UNSET:
            field_dict["status"] = status
        if total_amount is not UNSET:
            field_dict["totalAmount"] = total_amount
        if discount_amount is not UNSET:
            field_dict["discountAmount"] = discount_amount
        if discount_type is not UNSET:
            field_dict["discountType"] = discount_type
        if discount_rate is not UNSET:
            field_dict["discountRate"] = discount_rate
        if payment_terms_days is not UNSET:
            field_dict["paymentTermsDays"] = payment_terms_days
        if payment_method is not UNSET:
            field_dict["paymentMethod"] = payment_method
        if shipping_fee is not UNSET:
            field_dict["shippingFee"] = shipping_fee
        if vat_rate is not UNSET:
            field_dict["vatRate"] = vat_rate
        if vat_mode is not UNSET:
            field_dict["vatMode"] = vat_mode
        if final_amount is not UNSET:
            field_dict["finalAmount"] = final_amount
        if notes is not UNSET:
            field_dict["notes"] = notes
        if approved_by is not UNSET:
            field_dict["approvedBy"] = approved_by
        if approved_at is not UNSET:
            field_dict["approvedAt"] = approved_at
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if created_by_name is not UNSET:
            field_dict["createdByName"] = created_by_name
        if lines is not UNSET:
            field_dict["lines"] = lines
        if paid_amount is not UNSET:
            field_dict["paidAmount"] = paid_amount
        if payment_status is not UNSET:
            field_dict["paymentStatus"] = payment_status
        if payment_due_date is not UNSET:
            field_dict["paymentDueDate"] = payment_due_date
        if payment_breakdown is not UNSET:
            field_dict["paymentBreakdown"] = payment_breakdown
        if supplier_email is not UNSET:
            field_dict["supplierEmail"] = supplier_email

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.payment_row_dto import PaymentRowDto # noqa: PLC0415
        from ..models.purchase_order_line_dto import PurchaseOrderLineDto # noqa: PLC0415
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


        _supplier_id = d.pop("supplierId", UNSET)
        supplier_id: UUID | Unset
        if isinstance(_supplier_id,  Unset):
            supplier_id = UNSET
        else:
            supplier_id = UUID(_supplier_id)




        def _parse_supplier_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        supplier_name = _parse_supplier_name(d.pop("supplierName", UNSET))


        def _parse_supplier_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        supplier_code = _parse_supplier_code(d.pop("supplierCode", UNSET))


        _branch_id = d.pop("branchId", UNSET)
        branch_id: UUID | Unset
        if isinstance(_branch_id,  Unset):
            branch_id = UNSET
        else:
            branch_id = UUID(_branch_id)




        def _parse_branch_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        branch_name = _parse_branch_name(d.pop("branchName", UNSET))


        def _parse_expected_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expected_date_type_0 = datetime.date.fromisoformat(data)



                return expected_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        expected_date = _parse_expected_date(d.pop("expectedDate", UNSET))


        def _parse_order_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                order_date_type_0 = datetime.date.fromisoformat(data)



                return order_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        order_date = _parse_order_date(d.pop("orderDate", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        total_amount = d.pop("totalAmount", UNSET)

        discount_amount = d.pop("discountAmount", UNSET)

        def _parse_discount_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        discount_type = _parse_discount_type(d.pop("discountType", UNSET))


        def _parse_discount_rate(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        discount_rate = _parse_discount_rate(d.pop("discountRate", UNSET))


        def _parse_payment_terms_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        payment_terms_days = _parse_payment_terms_days(d.pop("paymentTermsDays", UNSET))


        def _parse_payment_method(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payment_method = _parse_payment_method(d.pop("paymentMethod", UNSET))


        shipping_fee = d.pop("shippingFee", UNSET)

        def _parse_vat_rate(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        vat_rate = _parse_vat_rate(d.pop("vatRate", UNSET))


        def _parse_vat_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vat_mode = _parse_vat_mode(d.pop("vatMode", UNSET))


        final_amount = d.pop("finalAmount", UNSET)

        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        def _parse_approved_by(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                approved_by_type_0 = UUID(data)



                return approved_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        approved_by = _parse_approved_by(d.pop("approvedBy", UNSET))


        def _parse_approved_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                approved_at_type_0 = datetime.datetime.fromisoformat(data)



                return approved_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        approved_at = _parse_approved_at(d.pop("approvedAt", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        _created_by = d.pop("createdBy", UNSET)
        created_by: UUID | Unset
        if isinstance(_created_by,  Unset):
            created_by = UNSET
        else:
            created_by = UUID(_created_by)




        def _parse_created_by_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_by_name = _parse_created_by_name(d.pop("createdByName", UNSET))


        def _parse_lines(data: object) -> list[PurchaseOrderLineDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                lines_type_0 = []
                _lines_type_0 = data
                for lines_type_0_item_data in (_lines_type_0):
                    lines_type_0_item = PurchaseOrderLineDto.from_dict(lines_type_0_item_data)



                    lines_type_0.append(lines_type_0_item)

                return lines_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PurchaseOrderLineDto] | None | Unset, data)

        lines = _parse_lines(d.pop("lines", UNSET))


        paid_amount = d.pop("paidAmount", UNSET)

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


        def _parse_payment_breakdown(data: object) -> list[PaymentRowDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                payment_breakdown_type_0 = []
                _payment_breakdown_type_0 = data
                for payment_breakdown_type_0_item_data in (_payment_breakdown_type_0):
                    payment_breakdown_type_0_item = PaymentRowDto.from_dict(payment_breakdown_type_0_item_data)



                    payment_breakdown_type_0.append(payment_breakdown_type_0_item)

                return payment_breakdown_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PaymentRowDto] | None | Unset, data)

        payment_breakdown = _parse_payment_breakdown(d.pop("paymentBreakdown", UNSET))


        def _parse_supplier_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        supplier_email = _parse_supplier_email(d.pop("supplierEmail", UNSET))


        purchase_order_dto = cls(
            id=id,
            code=code,
            supplier_id=supplier_id,
            supplier_name=supplier_name,
            supplier_code=supplier_code,
            branch_id=branch_id,
            branch_name=branch_name,
            expected_date=expected_date,
            order_date=order_date,
            status=status,
            total_amount=total_amount,
            discount_amount=discount_amount,
            discount_type=discount_type,
            discount_rate=discount_rate,
            payment_terms_days=payment_terms_days,
            payment_method=payment_method,
            shipping_fee=shipping_fee,
            vat_rate=vat_rate,
            vat_mode=vat_mode,
            final_amount=final_amount,
            notes=notes,
            approved_by=approved_by,
            approved_at=approved_at,
            created_at=created_at,
            created_by=created_by,
            created_by_name=created_by_name,
            lines=lines,
            paid_amount=paid_amount,
            payment_status=payment_status,
            payment_due_date=payment_due_date,
            payment_breakdown=payment_breakdown,
            supplier_email=supplier_email,
        )

        return purchase_order_dto

