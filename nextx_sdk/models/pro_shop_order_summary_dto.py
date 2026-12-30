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






T = TypeVar("T", bound="ProShopOrderSummaryDto")



@_attrs_define
class ProShopOrderSummaryDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    code: None | str | Unset = UNSET
    """ Mã """
    sold_on: datetime.date | Unset = UNSET
    """ Ngày bán """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    customer_name: None | str | Unset = UNSET
    """ Tên khách hàng """
    customer_phone: None | str | Unset = UNSET
    """ Số điện thoại khách """
    item_count: int | Unset = UNSET
    """ Số dòng hàng """
    subtotal: int | Unset = UNSET
    """ Tạm tính, VND """
    vat_amount: int | Unset = UNSET
    """ Tiền thuế GTGT, VND """
    total_amount: int | Unset = UNSET
    """ Tổng tiền, VND """
    payment_method: None | str | Unset = UNSET
    """ Cách thanh toán """
    sales_sync_status: None | str | Unset = UNSET
    """ Tình trạng chuyển sang Bán hàng: `None`, `Pending`, `Synced`, `Failed` """
    sales_order_code: None | str | Unset = UNSET
    """ Mã đơn hàng trong Bán hàng """
    cancelled_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm huỷ """
    cancel_reason: None | str | Unset = UNSET
    """ Lý do huỷ """
    branch_id: UUID | Unset = UNSET
    """ Id chi nhánh """
    branch_name: None | str | Unset = UNSET
    """ Tên chi nhánh """
    staff_id: None | Unset | UUID = UNSET
    """ Id nhân viên """
    staff_name: None | str | Unset = UNSET
    """ Tên nhân viên """
    member_id: None | Unset | UUID = UNSET
    """ Id hội viên """
    member_code: None | str | Unset = UNSET
    """ Mã hội viên """
    discount_amount: int | Unset = UNSET
    """ Tiền giảm giá, VND """
    paid_amount: int | Unset = UNSET
    """ Số tiền đã trả, VND """
    outstanding_amount: int | Unset = UNSET
    """ Số tiền còn thiếu, VND """
    returned_amount: int | Unset = UNSET
    """ Tiền hàng đã trả lại, VND """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        sold_on: str | Unset = UNSET
        if not isinstance(self.sold_on, Unset):
            sold_on = self.sold_on.isoformat()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        customer_name: None | str | Unset
        if isinstance(self.customer_name, Unset):
            customer_name = UNSET
        else:
            customer_name = self.customer_name

        customer_phone: None | str | Unset
        if isinstance(self.customer_phone, Unset):
            customer_phone = UNSET
        else:
            customer_phone = self.customer_phone

        item_count = self.item_count

        subtotal = self.subtotal

        vat_amount = self.vat_amount

        total_amount = self.total_amount

        payment_method: None | str | Unset
        if isinstance(self.payment_method, Unset):
            payment_method = UNSET
        else:
            payment_method = self.payment_method

        sales_sync_status: None | str | Unset
        if isinstance(self.sales_sync_status, Unset):
            sales_sync_status = UNSET
        else:
            sales_sync_status = self.sales_sync_status

        sales_order_code: None | str | Unset
        if isinstance(self.sales_order_code, Unset):
            sales_order_code = UNSET
        else:
            sales_order_code = self.sales_order_code

        cancelled_at: None | str | Unset
        if isinstance(self.cancelled_at, Unset):
            cancelled_at = UNSET
        elif isinstance(self.cancelled_at, datetime.datetime):
            cancelled_at = self.cancelled_at.isoformat()
        else:
            cancelled_at = self.cancelled_at

        cancel_reason: None | str | Unset
        if isinstance(self.cancel_reason, Unset):
            cancel_reason = UNSET
        else:
            cancel_reason = self.cancel_reason

        branch_id: str | Unset = UNSET
        if not isinstance(self.branch_id, Unset):
            branch_id = str(self.branch_id)

        branch_name: None | str | Unset
        if isinstance(self.branch_name, Unset):
            branch_name = UNSET
        else:
            branch_name = self.branch_name

        staff_id: None | str | Unset
        if isinstance(self.staff_id, Unset):
            staff_id = UNSET
        elif isinstance(self.staff_id, UUID):
            staff_id = str(self.staff_id)
        else:
            staff_id = self.staff_id

        staff_name: None | str | Unset
        if isinstance(self.staff_name, Unset):
            staff_name = UNSET
        else:
            staff_name = self.staff_name

        member_id: None | str | Unset
        if isinstance(self.member_id, Unset):
            member_id = UNSET
        elif isinstance(self.member_id, UUID):
            member_id = str(self.member_id)
        else:
            member_id = self.member_id

        member_code: None | str | Unset
        if isinstance(self.member_code, Unset):
            member_code = UNSET
        else:
            member_code = self.member_code

        discount_amount = self.discount_amount

        paid_amount = self.paid_amount

        outstanding_amount = self.outstanding_amount

        returned_amount = self.returned_amount


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if code is not UNSET:
            field_dict["code"] = code
        if sold_on is not UNSET:
            field_dict["soldOn"] = sold_on
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if customer_name is not UNSET:
            field_dict["customerName"] = customer_name
        if customer_phone is not UNSET:
            field_dict["customerPhone"] = customer_phone
        if item_count is not UNSET:
            field_dict["itemCount"] = item_count
        if subtotal is not UNSET:
            field_dict["subtotal"] = subtotal
        if vat_amount is not UNSET:
            field_dict["vatAmount"] = vat_amount
        if total_amount is not UNSET:
            field_dict["totalAmount"] = total_amount
        if payment_method is not UNSET:
            field_dict["paymentMethod"] = payment_method
        if sales_sync_status is not UNSET:
            field_dict["salesSyncStatus"] = sales_sync_status
        if sales_order_code is not UNSET:
            field_dict["salesOrderCode"] = sales_order_code
        if cancelled_at is not UNSET:
            field_dict["cancelledAt"] = cancelled_at
        if cancel_reason is not UNSET:
            field_dict["cancelReason"] = cancel_reason
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if branch_name is not UNSET:
            field_dict["branchName"] = branch_name
        if staff_id is not UNSET:
            field_dict["staffId"] = staff_id
        if staff_name is not UNSET:
            field_dict["staffName"] = staff_name
        if member_id is not UNSET:
            field_dict["memberId"] = member_id
        if member_code is not UNSET:
            field_dict["memberCode"] = member_code
        if discount_amount is not UNSET:
            field_dict["discountAmount"] = discount_amount
        if paid_amount is not UNSET:
            field_dict["paidAmount"] = paid_amount
        if outstanding_amount is not UNSET:
            field_dict["outstandingAmount"] = outstanding_amount
        if returned_amount is not UNSET:
            field_dict["returnedAmount"] = returned_amount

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


        _sold_on = d.pop("soldOn", UNSET)
        sold_on: datetime.date | Unset
        if isinstance(_sold_on,  Unset):
            sold_on = UNSET
        else:
            sold_on = datetime.date.fromisoformat(_sold_on)




        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        def _parse_customer_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        customer_name = _parse_customer_name(d.pop("customerName", UNSET))


        def _parse_customer_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        customer_phone = _parse_customer_phone(d.pop("customerPhone", UNSET))


        item_count = d.pop("itemCount", UNSET)

        subtotal = d.pop("subtotal", UNSET)

        vat_amount = d.pop("vatAmount", UNSET)

        total_amount = d.pop("totalAmount", UNSET)

        def _parse_payment_method(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payment_method = _parse_payment_method(d.pop("paymentMethod", UNSET))


        def _parse_sales_sync_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sales_sync_status = _parse_sales_sync_status(d.pop("salesSyncStatus", UNSET))


        def _parse_sales_order_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sales_order_code = _parse_sales_order_code(d.pop("salesOrderCode", UNSET))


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


        def _parse_cancel_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cancel_reason = _parse_cancel_reason(d.pop("cancelReason", UNSET))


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


        def _parse_staff_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                staff_id_type_0 = UUID(data)



                return staff_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        staff_id = _parse_staff_id(d.pop("staffId", UNSET))


        def _parse_staff_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        staff_name = _parse_staff_name(d.pop("staffName", UNSET))


        def _parse_member_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                member_id_type_0 = UUID(data)



                return member_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        member_id = _parse_member_id(d.pop("memberId", UNSET))


        def _parse_member_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        member_code = _parse_member_code(d.pop("memberCode", UNSET))


        discount_amount = d.pop("discountAmount", UNSET)

        paid_amount = d.pop("paidAmount", UNSET)

        outstanding_amount = d.pop("outstandingAmount", UNSET)

        returned_amount = d.pop("returnedAmount", UNSET)

        pro_shop_order_summary_dto = cls(
            id=id,
            code=code,
            sold_on=sold_on,
            created_at=created_at,
            customer_name=customer_name,
            customer_phone=customer_phone,
            item_count=item_count,
            subtotal=subtotal,
            vat_amount=vat_amount,
            total_amount=total_amount,
            payment_method=payment_method,
            sales_sync_status=sales_sync_status,
            sales_order_code=sales_order_code,
            cancelled_at=cancelled_at,
            cancel_reason=cancel_reason,
            branch_id=branch_id,
            branch_name=branch_name,
            staff_id=staff_id,
            staff_name=staff_name,
            member_id=member_id,
            member_code=member_code,
            discount_amount=discount_amount,
            paid_amount=paid_amount,
            outstanding_amount=outstanding_amount,
            returned_amount=returned_amount,
        )

        return pro_shop_order_summary_dto

