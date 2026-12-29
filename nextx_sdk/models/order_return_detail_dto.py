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
  from ..models.order_assignee_dto import OrderAssigneeDto
  from ..models.order_return_exchange_item_dto import OrderReturnExchangeItemDto
  from ..models.order_return_item_dto import OrderReturnItemDto
  from ..models.order_return_refund_payment_row_dto import OrderReturnRefundPaymentRowDto





T = TypeVar("T", bound="OrderReturnDetailDto")



@_attrs_define
class OrderReturnDetailDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    return_code: None | str | Unset = UNSET
    """ Mã phiếu trả """
    order_id: UUID | Unset = UNSET
    """ Id đơn hàng """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    reason: None | str | Unset = UNSET
    """ Lý do """
    return_type: None | str | Unset = UNSET
    """ Loại phiếu trả, ví dụ `REFUND` trả hoàn tiền, `EXCHANGE` đổi hàng """
    refund_amount: float | Unset = UNSET
    """ Số tiền hoàn, VND """
    refund_method: None | str | Unset = UNSET
    """ Cách hoàn tiền """
    notes: None | str | Unset = UNSET
    """ Ghi chú """
    processed_by: None | Unset | UUID = UNSET
    """ Id người xử lý """
    processed_at: datetime.datetime | None | Unset = UNSET
    """ Xử lý lúc """
    items: list[OrderReturnItemDto] | None | Unset = UNSET
    """ Các dòng hàng """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    updated_at: datetime.datetime | Unset = UNSET
    """ Thời điểm cập nhật gần nhất """
    original_order_code: None | str | Unset = UNSET
    """ Mã đơn gốc """
    contact_name: None | str | Unset = UNSET
    """ Tên khách """
    contact_phone: None | str | Unset = UNSET
    """ Số điện thoại của khách """
    branch_id: None | Unset | UUID = UNSET
    """ Id chi nhánh """
    branch_name: None | str | Unset = UNSET
    """ Tên chi nhánh """
    approved_by: None | Unset | UUID = UNSET
    """ Id người duyệt """
    approved_at: datetime.datetime | None | Unset = UNSET
    """ Duyệt lúc """
    completed_by: None | Unset | UUID = UNSET
    """ Id người hoàn tất """
    completed_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm hoàn tất """
    exchange_new_order_id: None | Unset | UUID = UNSET
    """ Id đơn đổi mới """
    qc_confirmed_at: datetime.datetime | None | Unset = UNSET
    """ Kiểm hàng đạt lúc """
    qc_rejected_at: datetime.datetime | None | Unset = UNSET
    """ Kiểm hàng không đạt lúc """
    qc_note: None | str | Unset = UNSET
    """ Ghi chú kiểm hàng """
    is_full_return: bool | Unset = UNSET
    """ Trả toàn bộ đơn """
    subtotal: float | Unset = UNSET
    """ Tạm tính, VND """
    order_discount_amount: float | Unset = UNSET
    """ Tiền giảm cả đơn, VND """
    sub_after_discount: float | Unset = UNSET
    """ Tạm tính sau giảm giá, VND """
    vat_amount: float | Unset = UNSET
    """ Tiền thuế GTGT, VND """
    grand_total: float | Unset = UNSET
    """ Tổng thanh toán, VND """
    refund_percent: float | Unset = UNSET
    """ Tỷ lệ hoàn, % """
    exchange_items: list[OrderReturnExchangeItemDto] | None | Unset = UNSET
    """ Các dòng hàng đổi """
    exchange_subtotal: float | Unset = UNSET
    """ Tạm tính hàng đổi, VND """
    exchange_discount_amount: float | Unset = UNSET
    """ Tiền giảm của hàng đổi, VND """
    exchange_vat_amount: float | Unset = UNSET
    """ Thuế của hàng đổi, VND """
    exchange_grand_total: float | Unset = UNSET
    """ Tổng tiền hàng đổi, VND """
    price_diff: float | Unset = UNSET
    """ Chênh lệch giá, VND """
    exchange_order_code: None | str | Unset = UNSET
    """ Mã đơn đổi """
    exchange_vat_percent: float | Unset = UNSET
    """ Thuế suất của hàng đổi, % """
    exchange_vat_mode: None | str | Unset = UNSET
    """ Cách tính thuế của hàng đổi """
    exchange_order_discount_type: None | str | Unset = UNSET
    """ Kiểu giảm của đơn đổi """
    exchange_order_discount_value: float | Unset = UNSET
    """ Mức giảm của đơn đổi """
    refund_payment_rows: list[OrderReturnRefundPaymentRowDto] | None | Unset = UNSET
    """ Các dòng hoàn tiền """
    settlement_amount: float | Unset = UNSET
    """ Số tiền phải tất toán, VND """
    settlement_direction: None | str | Unset = UNSET
    """ Ai phải trả phần chênh lệch """
    settled_amount: float | Unset = UNSET
    """ Số tiền đã tất toán, VND """
    order_discount_type: None | str | Unset = UNSET
    """ Kiểu giảm cả đơn """
    order_discount_rate: float | None | Unset = UNSET
    """ Tỷ lệ giảm cả đơn, % """
    order_vat_percent: float | Unset = UNSET
    """ Thuế suất cả đơn, % """
    original_paid_amount: float | Unset = UNSET
    """ Số tiền đã trả ở đơn gốc, VND """
    settled_payment_rows: list[OrderReturnRefundPaymentRowDto] | None | Unset = UNSET
    """ Các dòng đã tất toán """
    received_at_warehouse: bool | Unset = UNSET
    """ Kho đã nhận hàng """
    original_tags_intact: bool | Unset = UNSET
    """ Còn nguyên tem nhãn """
    return_date: datetime.datetime | None | Unset = UNSET
    """ Ngày trả """
    crm_contact_id: None | Unset | UUID = UNSET
    """ Id khách hàng trong CRM """
    outlet_id: None | Unset | UUID = UNSET
    """ Id điểm bán """
    force_full_cash_refund: bool | Unset = UNSET
    """ Hoàn đủ bằng tiền, không trừ nợ """
    refund_bank_account_id: None | Unset | UUID = UNSET
    """ Id tài khoản ngân hàng dùng để hoàn tiền """
    assigned_to_name: None | str | Unset = UNSET
    """ Tên người phụ trách """
    assignees: list[OrderAssigneeDto] | None | Unset = UNSET
    """ Những người phụ trách """
    receiving_branch_id: None | Unset | UUID = UNSET
    """ Id chi nhánh nhận hàng trả """
    exchange_branch_id: None | Unset | UUID = UNSET
    """ Id chi nhánh xuất hàng đổi """
    discount_after_vat: bool | Unset = UNSET
    """ `true` giảm giá sau khi tính thuế, `false` giảm trước thuế """
    managed_by: None | str | Unset = UNSET
    """ Phân hệ đang quản lý đơn """
    managed_refs: None | str | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.order_assignee_dto import OrderAssigneeDto # noqa: PLC0415
        from ..models.order_return_exchange_item_dto import OrderReturnExchangeItemDto # noqa: PLC0415
        from ..models.order_return_item_dto import OrderReturnItemDto # noqa: PLC0415
        from ..models.order_return_refund_payment_row_dto import OrderReturnRefundPaymentRowDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        return_code: None | str | Unset
        if isinstance(self.return_code, Unset):
            return_code = UNSET
        else:
            return_code = self.return_code

        order_id: str | Unset = UNSET
        if not isinstance(self.order_id, Unset):
            order_id = str(self.order_id)

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        return_type: None | str | Unset
        if isinstance(self.return_type, Unset):
            return_type = UNSET
        else:
            return_type = self.return_type

        refund_amount = self.refund_amount

        refund_method: None | str | Unset
        if isinstance(self.refund_method, Unset):
            refund_method = UNSET
        else:
            refund_method = self.refund_method

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        processed_by: None | str | Unset
        if isinstance(self.processed_by, Unset):
            processed_by = UNSET
        elif isinstance(self.processed_by, UUID):
            processed_by = str(self.processed_by)
        else:
            processed_by = self.processed_by

        processed_at: None | str | Unset
        if isinstance(self.processed_at, Unset):
            processed_at = UNSET
        elif isinstance(self.processed_at, datetime.datetime):
            processed_at = self.processed_at.isoformat()
        else:
            processed_at = self.processed_at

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

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        original_order_code: None | str | Unset
        if isinstance(self.original_order_code, Unset):
            original_order_code = UNSET
        else:
            original_order_code = self.original_order_code

        contact_name: None | str | Unset
        if isinstance(self.contact_name, Unset):
            contact_name = UNSET
        else:
            contact_name = self.contact_name

        contact_phone: None | str | Unset
        if isinstance(self.contact_phone, Unset):
            contact_phone = UNSET
        else:
            contact_phone = self.contact_phone

        branch_id: None | str | Unset
        if isinstance(self.branch_id, Unset):
            branch_id = UNSET
        elif isinstance(self.branch_id, UUID):
            branch_id = str(self.branch_id)
        else:
            branch_id = self.branch_id

        branch_name: None | str | Unset
        if isinstance(self.branch_name, Unset):
            branch_name = UNSET
        else:
            branch_name = self.branch_name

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

        completed_by: None | str | Unset
        if isinstance(self.completed_by, Unset):
            completed_by = UNSET
        elif isinstance(self.completed_by, UUID):
            completed_by = str(self.completed_by)
        else:
            completed_by = self.completed_by

        completed_at: None | str | Unset
        if isinstance(self.completed_at, Unset):
            completed_at = UNSET
        elif isinstance(self.completed_at, datetime.datetime):
            completed_at = self.completed_at.isoformat()
        else:
            completed_at = self.completed_at

        exchange_new_order_id: None | str | Unset
        if isinstance(self.exchange_new_order_id, Unset):
            exchange_new_order_id = UNSET
        elif isinstance(self.exchange_new_order_id, UUID):
            exchange_new_order_id = str(self.exchange_new_order_id)
        else:
            exchange_new_order_id = self.exchange_new_order_id

        qc_confirmed_at: None | str | Unset
        if isinstance(self.qc_confirmed_at, Unset):
            qc_confirmed_at = UNSET
        elif isinstance(self.qc_confirmed_at, datetime.datetime):
            qc_confirmed_at = self.qc_confirmed_at.isoformat()
        else:
            qc_confirmed_at = self.qc_confirmed_at

        qc_rejected_at: None | str | Unset
        if isinstance(self.qc_rejected_at, Unset):
            qc_rejected_at = UNSET
        elif isinstance(self.qc_rejected_at, datetime.datetime):
            qc_rejected_at = self.qc_rejected_at.isoformat()
        else:
            qc_rejected_at = self.qc_rejected_at

        qc_note: None | str | Unset
        if isinstance(self.qc_note, Unset):
            qc_note = UNSET
        else:
            qc_note = self.qc_note

        is_full_return = self.is_full_return

        subtotal = self.subtotal

        order_discount_amount = self.order_discount_amount

        sub_after_discount = self.sub_after_discount

        vat_amount = self.vat_amount

        grand_total = self.grand_total

        refund_percent = self.refund_percent

        exchange_items: list[dict[str, Any]] | None | Unset
        if isinstance(self.exchange_items, Unset):
            exchange_items = UNSET
        elif isinstance(self.exchange_items, list):
            exchange_items = []
            for exchange_items_type_0_item_data in self.exchange_items:
                exchange_items_type_0_item = exchange_items_type_0_item_data.to_dict()
                exchange_items.append(exchange_items_type_0_item)


        else:
            exchange_items = self.exchange_items

        exchange_subtotal = self.exchange_subtotal

        exchange_discount_amount = self.exchange_discount_amount

        exchange_vat_amount = self.exchange_vat_amount

        exchange_grand_total = self.exchange_grand_total

        price_diff = self.price_diff

        exchange_order_code: None | str | Unset
        if isinstance(self.exchange_order_code, Unset):
            exchange_order_code = UNSET
        else:
            exchange_order_code = self.exchange_order_code

        exchange_vat_percent = self.exchange_vat_percent

        exchange_vat_mode: None | str | Unset
        if isinstance(self.exchange_vat_mode, Unset):
            exchange_vat_mode = UNSET
        else:
            exchange_vat_mode = self.exchange_vat_mode

        exchange_order_discount_type: None | str | Unset
        if isinstance(self.exchange_order_discount_type, Unset):
            exchange_order_discount_type = UNSET
        else:
            exchange_order_discount_type = self.exchange_order_discount_type

        exchange_order_discount_value = self.exchange_order_discount_value

        refund_payment_rows: list[dict[str, Any]] | None | Unset
        if isinstance(self.refund_payment_rows, Unset):
            refund_payment_rows = UNSET
        elif isinstance(self.refund_payment_rows, list):
            refund_payment_rows = []
            for refund_payment_rows_type_0_item_data in self.refund_payment_rows:
                refund_payment_rows_type_0_item = refund_payment_rows_type_0_item_data.to_dict()
                refund_payment_rows.append(refund_payment_rows_type_0_item)


        else:
            refund_payment_rows = self.refund_payment_rows

        settlement_amount = self.settlement_amount

        settlement_direction: None | str | Unset
        if isinstance(self.settlement_direction, Unset):
            settlement_direction = UNSET
        else:
            settlement_direction = self.settlement_direction

        settled_amount = self.settled_amount

        order_discount_type: None | str | Unset
        if isinstance(self.order_discount_type, Unset):
            order_discount_type = UNSET
        else:
            order_discount_type = self.order_discount_type

        order_discount_rate: float | None | Unset
        if isinstance(self.order_discount_rate, Unset):
            order_discount_rate = UNSET
        else:
            order_discount_rate = self.order_discount_rate

        order_vat_percent = self.order_vat_percent

        original_paid_amount = self.original_paid_amount

        settled_payment_rows: list[dict[str, Any]] | None | Unset
        if isinstance(self.settled_payment_rows, Unset):
            settled_payment_rows = UNSET
        elif isinstance(self.settled_payment_rows, list):
            settled_payment_rows = []
            for settled_payment_rows_type_0_item_data in self.settled_payment_rows:
                settled_payment_rows_type_0_item = settled_payment_rows_type_0_item_data.to_dict()
                settled_payment_rows.append(settled_payment_rows_type_0_item)


        else:
            settled_payment_rows = self.settled_payment_rows

        received_at_warehouse = self.received_at_warehouse

        original_tags_intact = self.original_tags_intact

        return_date: None | str | Unset
        if isinstance(self.return_date, Unset):
            return_date = UNSET
        elif isinstance(self.return_date, datetime.datetime):
            return_date = self.return_date.isoformat()
        else:
            return_date = self.return_date

        crm_contact_id: None | str | Unset
        if isinstance(self.crm_contact_id, Unset):
            crm_contact_id = UNSET
        elif isinstance(self.crm_contact_id, UUID):
            crm_contact_id = str(self.crm_contact_id)
        else:
            crm_contact_id = self.crm_contact_id

        outlet_id: None | str | Unset
        if isinstance(self.outlet_id, Unset):
            outlet_id = UNSET
        elif isinstance(self.outlet_id, UUID):
            outlet_id = str(self.outlet_id)
        else:
            outlet_id = self.outlet_id

        force_full_cash_refund = self.force_full_cash_refund

        refund_bank_account_id: None | str | Unset
        if isinstance(self.refund_bank_account_id, Unset):
            refund_bank_account_id = UNSET
        elif isinstance(self.refund_bank_account_id, UUID):
            refund_bank_account_id = str(self.refund_bank_account_id)
        else:
            refund_bank_account_id = self.refund_bank_account_id

        assigned_to_name: None | str | Unset
        if isinstance(self.assigned_to_name, Unset):
            assigned_to_name = UNSET
        else:
            assigned_to_name = self.assigned_to_name

        assignees: list[dict[str, Any]] | None | Unset
        if isinstance(self.assignees, Unset):
            assignees = UNSET
        elif isinstance(self.assignees, list):
            assignees = []
            for assignees_type_0_item_data in self.assignees:
                assignees_type_0_item = assignees_type_0_item_data.to_dict()
                assignees.append(assignees_type_0_item)


        else:
            assignees = self.assignees

        receiving_branch_id: None | str | Unset
        if isinstance(self.receiving_branch_id, Unset):
            receiving_branch_id = UNSET
        elif isinstance(self.receiving_branch_id, UUID):
            receiving_branch_id = str(self.receiving_branch_id)
        else:
            receiving_branch_id = self.receiving_branch_id

        exchange_branch_id: None | str | Unset
        if isinstance(self.exchange_branch_id, Unset):
            exchange_branch_id = UNSET
        elif isinstance(self.exchange_branch_id, UUID):
            exchange_branch_id = str(self.exchange_branch_id)
        else:
            exchange_branch_id = self.exchange_branch_id

        discount_after_vat = self.discount_after_vat

        managed_by: None | str | Unset
        if isinstance(self.managed_by, Unset):
            managed_by = UNSET
        else:
            managed_by = self.managed_by

        managed_refs: None | str | Unset
        if isinstance(self.managed_refs, Unset):
            managed_refs = UNSET
        else:
            managed_refs = self.managed_refs


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if return_code is not UNSET:
            field_dict["returnCode"] = return_code
        if order_id is not UNSET:
            field_dict["orderId"] = order_id
        if status is not UNSET:
            field_dict["status"] = status
        if reason is not UNSET:
            field_dict["reason"] = reason
        if return_type is not UNSET:
            field_dict["returnType"] = return_type
        if refund_amount is not UNSET:
            field_dict["refundAmount"] = refund_amount
        if refund_method is not UNSET:
            field_dict["refundMethod"] = refund_method
        if notes is not UNSET:
            field_dict["notes"] = notes
        if processed_by is not UNSET:
            field_dict["processedBy"] = processed_by
        if processed_at is not UNSET:
            field_dict["processedAt"] = processed_at
        if items is not UNSET:
            field_dict["items"] = items
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if original_order_code is not UNSET:
            field_dict["originalOrderCode"] = original_order_code
        if contact_name is not UNSET:
            field_dict["contactName"] = contact_name
        if contact_phone is not UNSET:
            field_dict["contactPhone"] = contact_phone
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if branch_name is not UNSET:
            field_dict["branchName"] = branch_name
        if approved_by is not UNSET:
            field_dict["approvedBy"] = approved_by
        if approved_at is not UNSET:
            field_dict["approvedAt"] = approved_at
        if completed_by is not UNSET:
            field_dict["completedBy"] = completed_by
        if completed_at is not UNSET:
            field_dict["completedAt"] = completed_at
        if exchange_new_order_id is not UNSET:
            field_dict["exchangeNewOrderId"] = exchange_new_order_id
        if qc_confirmed_at is not UNSET:
            field_dict["qcConfirmedAt"] = qc_confirmed_at
        if qc_rejected_at is not UNSET:
            field_dict["qcRejectedAt"] = qc_rejected_at
        if qc_note is not UNSET:
            field_dict["qcNote"] = qc_note
        if is_full_return is not UNSET:
            field_dict["isFullReturn"] = is_full_return
        if subtotal is not UNSET:
            field_dict["subtotal"] = subtotal
        if order_discount_amount is not UNSET:
            field_dict["orderDiscountAmount"] = order_discount_amount
        if sub_after_discount is not UNSET:
            field_dict["subAfterDiscount"] = sub_after_discount
        if vat_amount is not UNSET:
            field_dict["vatAmount"] = vat_amount
        if grand_total is not UNSET:
            field_dict["grandTotal"] = grand_total
        if refund_percent is not UNSET:
            field_dict["refundPercent"] = refund_percent
        if exchange_items is not UNSET:
            field_dict["exchangeItems"] = exchange_items
        if exchange_subtotal is not UNSET:
            field_dict["exchangeSubtotal"] = exchange_subtotal
        if exchange_discount_amount is not UNSET:
            field_dict["exchangeDiscountAmount"] = exchange_discount_amount
        if exchange_vat_amount is not UNSET:
            field_dict["exchangeVatAmount"] = exchange_vat_amount
        if exchange_grand_total is not UNSET:
            field_dict["exchangeGrandTotal"] = exchange_grand_total
        if price_diff is not UNSET:
            field_dict["priceDiff"] = price_diff
        if exchange_order_code is not UNSET:
            field_dict["exchangeOrderCode"] = exchange_order_code
        if exchange_vat_percent is not UNSET:
            field_dict["exchangeVatPercent"] = exchange_vat_percent
        if exchange_vat_mode is not UNSET:
            field_dict["exchangeVatMode"] = exchange_vat_mode
        if exchange_order_discount_type is not UNSET:
            field_dict["exchangeOrderDiscountType"] = exchange_order_discount_type
        if exchange_order_discount_value is not UNSET:
            field_dict["exchangeOrderDiscountValue"] = exchange_order_discount_value
        if refund_payment_rows is not UNSET:
            field_dict["refundPaymentRows"] = refund_payment_rows
        if settlement_amount is not UNSET:
            field_dict["settlementAmount"] = settlement_amount
        if settlement_direction is not UNSET:
            field_dict["settlementDirection"] = settlement_direction
        if settled_amount is not UNSET:
            field_dict["settledAmount"] = settled_amount
        if order_discount_type is not UNSET:
            field_dict["orderDiscountType"] = order_discount_type
        if order_discount_rate is not UNSET:
            field_dict["orderDiscountRate"] = order_discount_rate
        if order_vat_percent is not UNSET:
            field_dict["orderVatPercent"] = order_vat_percent
        if original_paid_amount is not UNSET:
            field_dict["originalPaidAmount"] = original_paid_amount
        if settled_payment_rows is not UNSET:
            field_dict["settledPaymentRows"] = settled_payment_rows
        if received_at_warehouse is not UNSET:
            field_dict["receivedAtWarehouse"] = received_at_warehouse
        if original_tags_intact is not UNSET:
            field_dict["originalTagsIntact"] = original_tags_intact
        if return_date is not UNSET:
            field_dict["returnDate"] = return_date
        if crm_contact_id is not UNSET:
            field_dict["crmContactId"] = crm_contact_id
        if outlet_id is not UNSET:
            field_dict["outletId"] = outlet_id
        if force_full_cash_refund is not UNSET:
            field_dict["forceFullCashRefund"] = force_full_cash_refund
        if refund_bank_account_id is not UNSET:
            field_dict["refundBankAccountId"] = refund_bank_account_id
        if assigned_to_name is not UNSET:
            field_dict["assignedToName"] = assigned_to_name
        if assignees is not UNSET:
            field_dict["assignees"] = assignees
        if receiving_branch_id is not UNSET:
            field_dict["receivingBranchId"] = receiving_branch_id
        if exchange_branch_id is not UNSET:
            field_dict["exchangeBranchId"] = exchange_branch_id
        if discount_after_vat is not UNSET:
            field_dict["discountAfterVat"] = discount_after_vat
        if managed_by is not UNSET:
            field_dict["managedBy"] = managed_by
        if managed_refs is not UNSET:
            field_dict["managedRefs"] = managed_refs

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.order_assignee_dto import OrderAssigneeDto # noqa: PLC0415
        from ..models.order_return_exchange_item_dto import OrderReturnExchangeItemDto # noqa: PLC0415
        from ..models.order_return_item_dto import OrderReturnItemDto # noqa: PLC0415
        from ..models.order_return_refund_payment_row_dto import OrderReturnRefundPaymentRowDto # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_return_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        return_code = _parse_return_code(d.pop("returnCode", UNSET))


        _order_id = d.pop("orderId", UNSET)
        order_id: UUID | Unset
        if isinstance(_order_id,  Unset):
            order_id = UNSET
        else:
            order_id = UUID(_order_id)




        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))


        def _parse_return_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        return_type = _parse_return_type(d.pop("returnType", UNSET))


        refund_amount = d.pop("refundAmount", UNSET)

        def _parse_refund_method(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        refund_method = _parse_refund_method(d.pop("refundMethod", UNSET))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        def _parse_processed_by(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                processed_by_type_0 = UUID(data)



                return processed_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        processed_by = _parse_processed_by(d.pop("processedBy", UNSET))


        def _parse_processed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                processed_at_type_0 = datetime.datetime.fromisoformat(data)



                return processed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        processed_at = _parse_processed_at(d.pop("processedAt", UNSET))


        def _parse_items(data: object) -> list[OrderReturnItemDto] | None | Unset:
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
                    items_type_0_item = OrderReturnItemDto.from_dict(items_type_0_item_data)



                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[OrderReturnItemDto] | None | Unset, data)

        items = _parse_items(d.pop("items", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        _updated_at = d.pop("updatedAt", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at,  Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)




        def _parse_original_order_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        original_order_code = _parse_original_order_code(d.pop("originalOrderCode", UNSET))


        def _parse_contact_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_name = _parse_contact_name(d.pop("contactName", UNSET))


        def _parse_contact_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_phone = _parse_contact_phone(d.pop("contactPhone", UNSET))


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


        def _parse_branch_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        branch_name = _parse_branch_name(d.pop("branchName", UNSET))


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


        def _parse_completed_by(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                completed_by_type_0 = UUID(data)



                return completed_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        completed_by = _parse_completed_by(d.pop("completedBy", UNSET))


        def _parse_completed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                completed_at_type_0 = datetime.datetime.fromisoformat(data)



                return completed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        completed_at = _parse_completed_at(d.pop("completedAt", UNSET))


        def _parse_exchange_new_order_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                exchange_new_order_id_type_0 = UUID(data)



                return exchange_new_order_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        exchange_new_order_id = _parse_exchange_new_order_id(d.pop("exchangeNewOrderId", UNSET))


        def _parse_qc_confirmed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                qc_confirmed_at_type_0 = datetime.datetime.fromisoformat(data)



                return qc_confirmed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        qc_confirmed_at = _parse_qc_confirmed_at(d.pop("qcConfirmedAt", UNSET))


        def _parse_qc_rejected_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                qc_rejected_at_type_0 = datetime.datetime.fromisoformat(data)



                return qc_rejected_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        qc_rejected_at = _parse_qc_rejected_at(d.pop("qcRejectedAt", UNSET))


        def _parse_qc_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        qc_note = _parse_qc_note(d.pop("qcNote", UNSET))


        is_full_return = d.pop("isFullReturn", UNSET)

        subtotal = d.pop("subtotal", UNSET)

        order_discount_amount = d.pop("orderDiscountAmount", UNSET)

        sub_after_discount = d.pop("subAfterDiscount", UNSET)

        vat_amount = d.pop("vatAmount", UNSET)

        grand_total = d.pop("grandTotal", UNSET)

        refund_percent = d.pop("refundPercent", UNSET)

        def _parse_exchange_items(data: object) -> list[OrderReturnExchangeItemDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                exchange_items_type_0 = []
                _exchange_items_type_0 = data
                for exchange_items_type_0_item_data in (_exchange_items_type_0):
                    exchange_items_type_0_item = OrderReturnExchangeItemDto.from_dict(exchange_items_type_0_item_data)



                    exchange_items_type_0.append(exchange_items_type_0_item)

                return exchange_items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[OrderReturnExchangeItemDto] | None | Unset, data)

        exchange_items = _parse_exchange_items(d.pop("exchangeItems", UNSET))


        exchange_subtotal = d.pop("exchangeSubtotal", UNSET)

        exchange_discount_amount = d.pop("exchangeDiscountAmount", UNSET)

        exchange_vat_amount = d.pop("exchangeVatAmount", UNSET)

        exchange_grand_total = d.pop("exchangeGrandTotal", UNSET)

        price_diff = d.pop("priceDiff", UNSET)

        def _parse_exchange_order_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        exchange_order_code = _parse_exchange_order_code(d.pop("exchangeOrderCode", UNSET))


        exchange_vat_percent = d.pop("exchangeVatPercent", UNSET)

        def _parse_exchange_vat_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        exchange_vat_mode = _parse_exchange_vat_mode(d.pop("exchangeVatMode", UNSET))


        def _parse_exchange_order_discount_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        exchange_order_discount_type = _parse_exchange_order_discount_type(d.pop("exchangeOrderDiscountType", UNSET))


        exchange_order_discount_value = d.pop("exchangeOrderDiscountValue", UNSET)

        def _parse_refund_payment_rows(data: object) -> list[OrderReturnRefundPaymentRowDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                refund_payment_rows_type_0 = []
                _refund_payment_rows_type_0 = data
                for refund_payment_rows_type_0_item_data in (_refund_payment_rows_type_0):
                    refund_payment_rows_type_0_item = OrderReturnRefundPaymentRowDto.from_dict(refund_payment_rows_type_0_item_data)



                    refund_payment_rows_type_0.append(refund_payment_rows_type_0_item)

                return refund_payment_rows_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[OrderReturnRefundPaymentRowDto] | None | Unset, data)

        refund_payment_rows = _parse_refund_payment_rows(d.pop("refundPaymentRows", UNSET))


        settlement_amount = d.pop("settlementAmount", UNSET)

        def _parse_settlement_direction(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        settlement_direction = _parse_settlement_direction(d.pop("settlementDirection", UNSET))


        settled_amount = d.pop("settledAmount", UNSET)

        def _parse_order_discount_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        order_discount_type = _parse_order_discount_type(d.pop("orderDiscountType", UNSET))


        def _parse_order_discount_rate(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        order_discount_rate = _parse_order_discount_rate(d.pop("orderDiscountRate", UNSET))


        order_vat_percent = d.pop("orderVatPercent", UNSET)

        original_paid_amount = d.pop("originalPaidAmount", UNSET)

        def _parse_settled_payment_rows(data: object) -> list[OrderReturnRefundPaymentRowDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                settled_payment_rows_type_0 = []
                _settled_payment_rows_type_0 = data
                for settled_payment_rows_type_0_item_data in (_settled_payment_rows_type_0):
                    settled_payment_rows_type_0_item = OrderReturnRefundPaymentRowDto.from_dict(settled_payment_rows_type_0_item_data)



                    settled_payment_rows_type_0.append(settled_payment_rows_type_0_item)

                return settled_payment_rows_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[OrderReturnRefundPaymentRowDto] | None | Unset, data)

        settled_payment_rows = _parse_settled_payment_rows(d.pop("settledPaymentRows", UNSET))


        received_at_warehouse = d.pop("receivedAtWarehouse", UNSET)

        original_tags_intact = d.pop("originalTagsIntact", UNSET)

        def _parse_return_date(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                return_date_type_0 = datetime.datetime.fromisoformat(data)



                return return_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        return_date = _parse_return_date(d.pop("returnDate", UNSET))


        def _parse_crm_contact_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                crm_contact_id_type_0 = UUID(data)



                return crm_contact_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        crm_contact_id = _parse_crm_contact_id(d.pop("crmContactId", UNSET))


        def _parse_outlet_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                outlet_id_type_0 = UUID(data)



                return outlet_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        outlet_id = _parse_outlet_id(d.pop("outletId", UNSET))


        force_full_cash_refund = d.pop("forceFullCashRefund", UNSET)

        def _parse_refund_bank_account_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                refund_bank_account_id_type_0 = UUID(data)



                return refund_bank_account_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        refund_bank_account_id = _parse_refund_bank_account_id(d.pop("refundBankAccountId", UNSET))


        def _parse_assigned_to_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        assigned_to_name = _parse_assigned_to_name(d.pop("assignedToName", UNSET))


        def _parse_assignees(data: object) -> list[OrderAssigneeDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                assignees_type_0 = []
                _assignees_type_0 = data
                for assignees_type_0_item_data in (_assignees_type_0):
                    assignees_type_0_item = OrderAssigneeDto.from_dict(assignees_type_0_item_data)



                    assignees_type_0.append(assignees_type_0_item)

                return assignees_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[OrderAssigneeDto] | None | Unset, data)

        assignees = _parse_assignees(d.pop("assignees", UNSET))


        def _parse_receiving_branch_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                receiving_branch_id_type_0 = UUID(data)



                return receiving_branch_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        receiving_branch_id = _parse_receiving_branch_id(d.pop("receivingBranchId", UNSET))


        def _parse_exchange_branch_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                exchange_branch_id_type_0 = UUID(data)



                return exchange_branch_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        exchange_branch_id = _parse_exchange_branch_id(d.pop("exchangeBranchId", UNSET))


        discount_after_vat = d.pop("discountAfterVat", UNSET)

        def _parse_managed_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        managed_by = _parse_managed_by(d.pop("managedBy", UNSET))


        def _parse_managed_refs(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        managed_refs = _parse_managed_refs(d.pop("managedRefs", UNSET))


        order_return_detail_dto = cls(
            id=id,
            return_code=return_code,
            order_id=order_id,
            status=status,
            reason=reason,
            return_type=return_type,
            refund_amount=refund_amount,
            refund_method=refund_method,
            notes=notes,
            processed_by=processed_by,
            processed_at=processed_at,
            items=items,
            created_at=created_at,
            updated_at=updated_at,
            original_order_code=original_order_code,
            contact_name=contact_name,
            contact_phone=contact_phone,
            branch_id=branch_id,
            branch_name=branch_name,
            approved_by=approved_by,
            approved_at=approved_at,
            completed_by=completed_by,
            completed_at=completed_at,
            exchange_new_order_id=exchange_new_order_id,
            qc_confirmed_at=qc_confirmed_at,
            qc_rejected_at=qc_rejected_at,
            qc_note=qc_note,
            is_full_return=is_full_return,
            subtotal=subtotal,
            order_discount_amount=order_discount_amount,
            sub_after_discount=sub_after_discount,
            vat_amount=vat_amount,
            grand_total=grand_total,
            refund_percent=refund_percent,
            exchange_items=exchange_items,
            exchange_subtotal=exchange_subtotal,
            exchange_discount_amount=exchange_discount_amount,
            exchange_vat_amount=exchange_vat_amount,
            exchange_grand_total=exchange_grand_total,
            price_diff=price_diff,
            exchange_order_code=exchange_order_code,
            exchange_vat_percent=exchange_vat_percent,
            exchange_vat_mode=exchange_vat_mode,
            exchange_order_discount_type=exchange_order_discount_type,
            exchange_order_discount_value=exchange_order_discount_value,
            refund_payment_rows=refund_payment_rows,
            settlement_amount=settlement_amount,
            settlement_direction=settlement_direction,
            settled_amount=settled_amount,
            order_discount_type=order_discount_type,
            order_discount_rate=order_discount_rate,
            order_vat_percent=order_vat_percent,
            original_paid_amount=original_paid_amount,
            settled_payment_rows=settled_payment_rows,
            received_at_warehouse=received_at_warehouse,
            original_tags_intact=original_tags_intact,
            return_date=return_date,
            crm_contact_id=crm_contact_id,
            outlet_id=outlet_id,
            force_full_cash_refund=force_full_cash_refund,
            refund_bank_account_id=refund_bank_account_id,
            assigned_to_name=assigned_to_name,
            assignees=assignees,
            receiving_branch_id=receiving_branch_id,
            exchange_branch_id=exchange_branch_id,
            discount_after_vat=discount_after_vat,
            managed_by=managed_by,
            managed_refs=managed_refs,
        )

        return order_return_detail_dto

