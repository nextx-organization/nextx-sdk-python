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
  from ..models.sales_order_item_dto import SalesOrderItemDto





T = TypeVar("T", bound="SalesOrderDetailDto")



@_attrs_define
class SalesOrderDetailDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    order_code: None | str | Unset = UNSET
    """ Mã đơn hàng """
    order_type: None | str | Unset = UNSET
    """ Loại đơn, ví dụ `SALE` đơn bán, `PRE_ORDER` đơn đặt """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    subtotal: float | Unset = UNSET
    """ Tạm tính, VND """
    discount_amount: float | Unset = UNSET
    """ Tiền giảm giá, VND """
    tax_amount: float | Unset = UNSET
    """ Tiền thuế, VND """
    total: float | Unset = UNSET
    """ Tổng cộng """
    paid_amount: float | Unset = UNSET
    """ Số tiền đã trả, VND """
    crm_contact_id: UUID | Unset = UNSET
    """ Id khách hàng trong CRM """
    contact_name: None | str | Unset = UNSET
    """ Tên khách """
    branch_id: UUID | Unset = UNSET
    """ Id chi nhánh """
    branch_name: None | str | Unset = UNSET
    """ Tên chi nhánh """
    assigned_to: None | Unset | UUID = UNSET
    """ Id người phụ trách """
    assigned_to_name: None | str | Unset = UNSET
    """ Tên người phụ trách """
    payment_method: None | str | Unset = UNSET
    """ Cách thanh toán """
    notes: None | str | Unset = UNSET
    """ Ghi chú """
    cancel_reason: None | str | Unset = UNSET
    """ Lý do huỷ """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    confirmed_at: datetime.datetime | None | Unset = UNSET
    """ Xác nhận lúc """
    completed_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm hoàn tất """
    cancelled_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm huỷ """
    items: list[SalesOrderItemDto] | None | Unset = UNSET
    """ Danh sách các dòng """
    discount_type: None | str | Unset = UNSET
    """ Kiểu giảm giá: `PERCENT` theo %, `AMOUNT` theo số tiền """
    discount_value: float | None | Unset = UNSET
    """ Mức giảm, hiểu theo `discountType` """
    vat_percent: float | None | Unset = UNSET
    """ Thuế suất GTGT, % """
    vat_included: bool | Unset = UNSET
    """ Giá đã gồm thuế GTGT """
    gross_amount: float | Unset = UNSET
    """ Tiền hàng trước giảm, VND """
    line_discount_amount: float | Unset = UNSET
    """ Tiền giảm trên các dòng, VND """
    vat_mode: None | str | Unset = UNSET
    """ Cách tính thuế: `per_product` theo từng hàng, `per_order` cho cả đơn """
    deposit_amount: float | Unset = UNSET
    """ Tiền đặt cọc, VND """
    deposit_payment_method: None | str | Unset = UNSET
    """ Cách trả tiền cọc """
    expected_delivery_date: datetime.datetime | None | Unset = UNSET
    """ Ngày giao dự kiến """
    outlet_id: None | Unset | UUID = UNSET
    """ Id điểm bán """
    outlet_name: None | str | Unset = UNSET
    """ Tên điểm bán """
    created_by: None | Unset | UUID = UNSET
    """ Id người tạo """
    delivery_employee_id: None | Unset | UUID = UNSET
    """ Id nhân viên giao hàng """
    delivery_employee_name: None | str | Unset = UNSET
    """ Tên nhân viên giao """
    delivery_id: None | Unset | UUID = UNSET
    """ Id phiếu giao """
    delivery_status: None | str | Unset = UNSET
    """ Trạng thái giao """
    bank_account_id: None | Unset | UUID = UNSET
    """ Id tài khoản ngân hàng nhận hoặc chi tiền """
    assignee_ids: list[UUID] | None | Unset = UNSET
    """ Id những người được giao """
    deposit_deducted: float | None | Unset = UNSET
    """ Tiền cọc đã trừ, VND """
    discount_after_vat: bool | Unset = UNSET
    """ `true` giảm giá sau khi tính thuế, `false` giảm trước thuế """
    delivered_at: datetime.datetime | None | Unset = UNSET
    """ Giao xong lúc """





    def to_dict(self) -> dict[str, Any]:
        from ..models.sales_order_item_dto import SalesOrderItemDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        order_code: None | str | Unset
        if isinstance(self.order_code, Unset):
            order_code = UNSET
        else:
            order_code = self.order_code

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

        subtotal = self.subtotal

        discount_amount = self.discount_amount

        tax_amount = self.tax_amount

        total = self.total

        paid_amount = self.paid_amount

        crm_contact_id: str | Unset = UNSET
        if not isinstance(self.crm_contact_id, Unset):
            crm_contact_id = str(self.crm_contact_id)

        contact_name: None | str | Unset
        if isinstance(self.contact_name, Unset):
            contact_name = UNSET
        else:
            contact_name = self.contact_name

        branch_id: str | Unset = UNSET
        if not isinstance(self.branch_id, Unset):
            branch_id = str(self.branch_id)

        branch_name: None | str | Unset
        if isinstance(self.branch_name, Unset):
            branch_name = UNSET
        else:
            branch_name = self.branch_name

        assigned_to: None | str | Unset
        if isinstance(self.assigned_to, Unset):
            assigned_to = UNSET
        elif isinstance(self.assigned_to, UUID):
            assigned_to = str(self.assigned_to)
        else:
            assigned_to = self.assigned_to

        assigned_to_name: None | str | Unset
        if isinstance(self.assigned_to_name, Unset):
            assigned_to_name = UNSET
        else:
            assigned_to_name = self.assigned_to_name

        payment_method: None | str | Unset
        if isinstance(self.payment_method, Unset):
            payment_method = UNSET
        else:
            payment_method = self.payment_method

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        cancel_reason: None | str | Unset
        if isinstance(self.cancel_reason, Unset):
            cancel_reason = UNSET
        else:
            cancel_reason = self.cancel_reason

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        confirmed_at: None | str | Unset
        if isinstance(self.confirmed_at, Unset):
            confirmed_at = UNSET
        elif isinstance(self.confirmed_at, datetime.datetime):
            confirmed_at = self.confirmed_at.isoformat()
        else:
            confirmed_at = self.confirmed_at

        completed_at: None | str | Unset
        if isinstance(self.completed_at, Unset):
            completed_at = UNSET
        elif isinstance(self.completed_at, datetime.datetime):
            completed_at = self.completed_at.isoformat()
        else:
            completed_at = self.completed_at

        cancelled_at: None | str | Unset
        if isinstance(self.cancelled_at, Unset):
            cancelled_at = UNSET
        elif isinstance(self.cancelled_at, datetime.datetime):
            cancelled_at = self.cancelled_at.isoformat()
        else:
            cancelled_at = self.cancelled_at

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

        vat_included = self.vat_included

        gross_amount = self.gross_amount

        line_discount_amount = self.line_discount_amount

        vat_mode: None | str | Unset
        if isinstance(self.vat_mode, Unset):
            vat_mode = UNSET
        else:
            vat_mode = self.vat_mode

        deposit_amount = self.deposit_amount

        deposit_payment_method: None | str | Unset
        if isinstance(self.deposit_payment_method, Unset):
            deposit_payment_method = UNSET
        else:
            deposit_payment_method = self.deposit_payment_method

        expected_delivery_date: None | str | Unset
        if isinstance(self.expected_delivery_date, Unset):
            expected_delivery_date = UNSET
        elif isinstance(self.expected_delivery_date, datetime.datetime):
            expected_delivery_date = self.expected_delivery_date.isoformat()
        else:
            expected_delivery_date = self.expected_delivery_date

        outlet_id: None | str | Unset
        if isinstance(self.outlet_id, Unset):
            outlet_id = UNSET
        elif isinstance(self.outlet_id, UUID):
            outlet_id = str(self.outlet_id)
        else:
            outlet_id = self.outlet_id

        outlet_name: None | str | Unset
        if isinstance(self.outlet_name, Unset):
            outlet_name = UNSET
        else:
            outlet_name = self.outlet_name

        created_by: None | str | Unset
        if isinstance(self.created_by, Unset):
            created_by = UNSET
        elif isinstance(self.created_by, UUID):
            created_by = str(self.created_by)
        else:
            created_by = self.created_by

        delivery_employee_id: None | str | Unset
        if isinstance(self.delivery_employee_id, Unset):
            delivery_employee_id = UNSET
        elif isinstance(self.delivery_employee_id, UUID):
            delivery_employee_id = str(self.delivery_employee_id)
        else:
            delivery_employee_id = self.delivery_employee_id

        delivery_employee_name: None | str | Unset
        if isinstance(self.delivery_employee_name, Unset):
            delivery_employee_name = UNSET
        else:
            delivery_employee_name = self.delivery_employee_name

        delivery_id: None | str | Unset
        if isinstance(self.delivery_id, Unset):
            delivery_id = UNSET
        elif isinstance(self.delivery_id, UUID):
            delivery_id = str(self.delivery_id)
        else:
            delivery_id = self.delivery_id

        delivery_status: None | str | Unset
        if isinstance(self.delivery_status, Unset):
            delivery_status = UNSET
        else:
            delivery_status = self.delivery_status

        bank_account_id: None | str | Unset
        if isinstance(self.bank_account_id, Unset):
            bank_account_id = UNSET
        elif isinstance(self.bank_account_id, UUID):
            bank_account_id = str(self.bank_account_id)
        else:
            bank_account_id = self.bank_account_id

        assignee_ids: list[str] | None | Unset
        if isinstance(self.assignee_ids, Unset):
            assignee_ids = UNSET
        elif isinstance(self.assignee_ids, list):
            assignee_ids = []
            for assignee_ids_type_0_item_data in self.assignee_ids:
                assignee_ids_type_0_item = str(assignee_ids_type_0_item_data)
                assignee_ids.append(assignee_ids_type_0_item)


        else:
            assignee_ids = self.assignee_ids

        deposit_deducted: float | None | Unset
        if isinstance(self.deposit_deducted, Unset):
            deposit_deducted = UNSET
        else:
            deposit_deducted = self.deposit_deducted

        discount_after_vat = self.discount_after_vat

        delivered_at: None | str | Unset
        if isinstance(self.delivered_at, Unset):
            delivered_at = UNSET
        elif isinstance(self.delivered_at, datetime.datetime):
            delivered_at = self.delivered_at.isoformat()
        else:
            delivered_at = self.delivered_at


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if order_code is not UNSET:
            field_dict["orderCode"] = order_code
        if order_type is not UNSET:
            field_dict["orderType"] = order_type
        if status is not UNSET:
            field_dict["status"] = status
        if subtotal is not UNSET:
            field_dict["subtotal"] = subtotal
        if discount_amount is not UNSET:
            field_dict["discountAmount"] = discount_amount
        if tax_amount is not UNSET:
            field_dict["taxAmount"] = tax_amount
        if total is not UNSET:
            field_dict["total"] = total
        if paid_amount is not UNSET:
            field_dict["paidAmount"] = paid_amount
        if crm_contact_id is not UNSET:
            field_dict["crmContactId"] = crm_contact_id
        if contact_name is not UNSET:
            field_dict["contactName"] = contact_name
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if branch_name is not UNSET:
            field_dict["branchName"] = branch_name
        if assigned_to is not UNSET:
            field_dict["assignedTo"] = assigned_to
        if assigned_to_name is not UNSET:
            field_dict["assignedToName"] = assigned_to_name
        if payment_method is not UNSET:
            field_dict["paymentMethod"] = payment_method
        if notes is not UNSET:
            field_dict["notes"] = notes
        if cancel_reason is not UNSET:
            field_dict["cancelReason"] = cancel_reason
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if confirmed_at is not UNSET:
            field_dict["confirmedAt"] = confirmed_at
        if completed_at is not UNSET:
            field_dict["completedAt"] = completed_at
        if cancelled_at is not UNSET:
            field_dict["cancelledAt"] = cancelled_at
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
        if gross_amount is not UNSET:
            field_dict["grossAmount"] = gross_amount
        if line_discount_amount is not UNSET:
            field_dict["lineDiscountAmount"] = line_discount_amount
        if vat_mode is not UNSET:
            field_dict["vatMode"] = vat_mode
        if deposit_amount is not UNSET:
            field_dict["depositAmount"] = deposit_amount
        if deposit_payment_method is not UNSET:
            field_dict["depositPaymentMethod"] = deposit_payment_method
        if expected_delivery_date is not UNSET:
            field_dict["expectedDeliveryDate"] = expected_delivery_date
        if outlet_id is not UNSET:
            field_dict["outletId"] = outlet_id
        if outlet_name is not UNSET:
            field_dict["outletName"] = outlet_name
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if delivery_employee_id is not UNSET:
            field_dict["deliveryEmployeeId"] = delivery_employee_id
        if delivery_employee_name is not UNSET:
            field_dict["deliveryEmployeeName"] = delivery_employee_name
        if delivery_id is not UNSET:
            field_dict["deliveryId"] = delivery_id
        if delivery_status is not UNSET:
            field_dict["deliveryStatus"] = delivery_status
        if bank_account_id is not UNSET:
            field_dict["bankAccountId"] = bank_account_id
        if assignee_ids is not UNSET:
            field_dict["assigneeIds"] = assignee_ids
        if deposit_deducted is not UNSET:
            field_dict["depositDeducted"] = deposit_deducted
        if discount_after_vat is not UNSET:
            field_dict["discountAfterVat"] = discount_after_vat
        if delivered_at is not UNSET:
            field_dict["deliveredAt"] = delivered_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sales_order_item_dto import SalesOrderItemDto # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_order_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        order_code = _parse_order_code(d.pop("orderCode", UNSET))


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


        subtotal = d.pop("subtotal", UNSET)

        discount_amount = d.pop("discountAmount", UNSET)

        tax_amount = d.pop("taxAmount", UNSET)

        total = d.pop("total", UNSET)

        paid_amount = d.pop("paidAmount", UNSET)

        _crm_contact_id = d.pop("crmContactId", UNSET)
        crm_contact_id: UUID | Unset
        if isinstance(_crm_contact_id,  Unset):
            crm_contact_id = UNSET
        else:
            crm_contact_id = UUID(_crm_contact_id)




        def _parse_contact_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_name = _parse_contact_name(d.pop("contactName", UNSET))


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


        def _parse_assigned_to_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        assigned_to_name = _parse_assigned_to_name(d.pop("assignedToName", UNSET))


        def _parse_payment_method(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payment_method = _parse_payment_method(d.pop("paymentMethod", UNSET))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        def _parse_cancel_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cancel_reason = _parse_cancel_reason(d.pop("cancelReason", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        def _parse_confirmed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                confirmed_at_type_0 = datetime.datetime.fromisoformat(data)



                return confirmed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        confirmed_at = _parse_confirmed_at(d.pop("confirmedAt", UNSET))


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


        def _parse_cancelled_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                cancelled_at_type_0 = datetime.datetime.fromisoformat(data)



                return cancelled_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        cancelled_at = _parse_cancelled_at(d.pop("cancelledAt", UNSET))


        def _parse_items(data: object) -> list[SalesOrderItemDto] | None | Unset:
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
                    items_type_0_item = SalesOrderItemDto.from_dict(items_type_0_item_data)



                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SalesOrderItemDto] | None | Unset, data)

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


        vat_included = d.pop("vatIncluded", UNSET)

        gross_amount = d.pop("grossAmount", UNSET)

        line_discount_amount = d.pop("lineDiscountAmount", UNSET)

        def _parse_vat_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vat_mode = _parse_vat_mode(d.pop("vatMode", UNSET))


        deposit_amount = d.pop("depositAmount", UNSET)

        def _parse_deposit_payment_method(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        deposit_payment_method = _parse_deposit_payment_method(d.pop("depositPaymentMethod", UNSET))


        def _parse_expected_delivery_date(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expected_delivery_date_type_0 = datetime.datetime.fromisoformat(data)



                return expected_delivery_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        expected_delivery_date = _parse_expected_delivery_date(d.pop("expectedDeliveryDate", UNSET))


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


        def _parse_outlet_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        outlet_name = _parse_outlet_name(d.pop("outletName", UNSET))


        def _parse_created_by(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_by_type_0 = UUID(data)



                return created_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        created_by = _parse_created_by(d.pop("createdBy", UNSET))


        def _parse_delivery_employee_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                delivery_employee_id_type_0 = UUID(data)



                return delivery_employee_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        delivery_employee_id = _parse_delivery_employee_id(d.pop("deliveryEmployeeId", UNSET))


        def _parse_delivery_employee_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        delivery_employee_name = _parse_delivery_employee_name(d.pop("deliveryEmployeeName", UNSET))


        def _parse_delivery_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                delivery_id_type_0 = UUID(data)



                return delivery_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        delivery_id = _parse_delivery_id(d.pop("deliveryId", UNSET))


        def _parse_delivery_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        delivery_status = _parse_delivery_status(d.pop("deliveryStatus", UNSET))


        def _parse_bank_account_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                bank_account_id_type_0 = UUID(data)



                return bank_account_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        bank_account_id = _parse_bank_account_id(d.pop("bankAccountId", UNSET))


        def _parse_assignee_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                assignee_ids_type_0 = []
                _assignee_ids_type_0 = data
                for assignee_ids_type_0_item_data in (_assignee_ids_type_0):
                    assignee_ids_type_0_item = UUID(assignee_ids_type_0_item_data)



                    assignee_ids_type_0.append(assignee_ids_type_0_item)

                return assignee_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        assignee_ids = _parse_assignee_ids(d.pop("assigneeIds", UNSET))


        def _parse_deposit_deducted(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        deposit_deducted = _parse_deposit_deducted(d.pop("depositDeducted", UNSET))


        discount_after_vat = d.pop("discountAfterVat", UNSET)

        def _parse_delivered_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                delivered_at_type_0 = datetime.datetime.fromisoformat(data)



                return delivered_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        delivered_at = _parse_delivered_at(d.pop("deliveredAt", UNSET))


        sales_order_detail_dto = cls(
            id=id,
            order_code=order_code,
            order_type=order_type,
            status=status,
            subtotal=subtotal,
            discount_amount=discount_amount,
            tax_amount=tax_amount,
            total=total,
            paid_amount=paid_amount,
            crm_contact_id=crm_contact_id,
            contact_name=contact_name,
            branch_id=branch_id,
            branch_name=branch_name,
            assigned_to=assigned_to,
            assigned_to_name=assigned_to_name,
            payment_method=payment_method,
            notes=notes,
            cancel_reason=cancel_reason,
            created_at=created_at,
            confirmed_at=confirmed_at,
            completed_at=completed_at,
            cancelled_at=cancelled_at,
            items=items,
            discount_type=discount_type,
            discount_value=discount_value,
            vat_percent=vat_percent,
            vat_included=vat_included,
            gross_amount=gross_amount,
            line_discount_amount=line_discount_amount,
            vat_mode=vat_mode,
            deposit_amount=deposit_amount,
            deposit_payment_method=deposit_payment_method,
            expected_delivery_date=expected_delivery_date,
            outlet_id=outlet_id,
            outlet_name=outlet_name,
            created_by=created_by,
            delivery_employee_id=delivery_employee_id,
            delivery_employee_name=delivery_employee_name,
            delivery_id=delivery_id,
            delivery_status=delivery_status,
            bank_account_id=bank_account_id,
            assignee_ids=assignee_ids,
            deposit_deducted=deposit_deducted,
            discount_after_vat=discount_after_vat,
            delivered_at=delivered_at,
        )

        return sales_order_detail_dto

