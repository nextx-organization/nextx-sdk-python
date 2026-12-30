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
  from ..models.pro_shop_order_item_dto import ProShopOrderItemDto
  from ..models.pro_shop_order_payment_dto import ProShopOrderPaymentDto
  from ..models.pro_shop_order_return_dto import ProShopOrderReturnDto





T = TypeVar("T", bound="ProShopOrderDetailDto")



@_attrs_define
class ProShopOrderDetailDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    code: None | str | Unset = UNSET
    """ Mã """
    sold_on: datetime.date | Unset = UNSET
    """ Ngày bán """
    branch_id: UUID | Unset = UNSET
    """ Id chi nhánh """
    member_id: None | Unset | UUID = UNSET
    """ Id hội viên """
    customer_name: None | str | Unset = UNSET
    """ Tên khách hàng """
    customer_phone: None | str | Unset = UNSET
    """ Số điện thoại khách """
    payment_method: None | str | Unset = UNSET
    """ Cách thanh toán """
    subtotal: int | Unset = UNSET
    """ Tạm tính, VND """
    vat_amount: int | Unset = UNSET
    """ Tiền thuế GTGT, VND """
    total_amount: int | Unset = UNSET
    """ Tổng tiền, VND """
    tendered_amount: int | Unset = UNSET
    """ Tiền khách đưa, VND """
    notes: None | str | Unset = UNSET
    """ Ghi chú """
    sales_sync_status: None | str | Unset = UNSET
    """ Tình trạng chuyển sang Bán hàng: `None`, `Pending`, `Synced`, `Failed` """
    sales_order_code: None | str | Unset = UNSET
    """ Mã đơn hàng trong Bán hàng """
    items: list[ProShopOrderItemDto] | None | Unset = UNSET
    """ Danh sách các dòng """
    branch_name: None | str | Unset = UNSET
    """ Tên chi nhánh """
    member_code: None | str | Unset = UNSET
    """ Mã hội viên """
    staff_id: None | Unset | UUID = UNSET
    """ Id nhân viên """
    staff_name: None | str | Unset = UNSET
    """ Tên nhân viên """
    contract_id: None | Unset | UUID = UNSET
    """ Id hợp đồng """
    contract_code: None | str | Unset = UNSET
    """ Mã hợp đồng """
    discount_type: None | str | Unset = UNSET
    """ Kiểu giảm giá: `PERCENT` theo %, `AMOUNT` theo số tiền """
    discount_value: float | Unset = UNSET
    """ Mức giảm, hiểu theo `discountType` """
    line_discount_amount: int | Unset = UNSET
    """ Tiền giảm trên các dòng, VND """
    order_discount_amount: int | Unset = UNSET
    """ Tiền giảm cả đơn, VND """
    discount_amount: int | Unset = UNSET
    """ Tiền giảm giá, VND """
    vat_percent: float | Unset = UNSET
    """ Thuế suất GTGT, % """
    paid_amount: int | Unset = UNSET
    """ Số tiền đã trả, VND """
    outstanding_amount: int | Unset = UNSET
    """ Số tiền còn thiếu, VND """
    returned_amount: int | Unset = UNSET
    """ Tiền hàng đã trả lại, VND """
    cancelled_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm huỷ """
    cancelled_by: None | Unset | UUID = UNSET
    """ Id người huỷ """
    cancelled_by_name: None | str | Unset = UNSET
    """ Tên người huỷ """
    cancel_reason: None | str | Unset = UNSET
    """ Lý do huỷ """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    created_by: UUID | Unset = UNSET
    """ Id người tạo """
    created_by_name: None | str | Unset = UNSET
    """ Người tạo """
    payments: list[ProShopOrderPaymentDto] | None | Unset = UNSET
    """ Các lần thanh toán """
    returns: list[ProShopOrderReturnDto] | None | Unset = UNSET
    """ Các phiếu trả """





    def to_dict(self) -> dict[str, Any]:
        from ..models.pro_shop_order_item_dto import ProShopOrderItemDto # noqa: PLC0415
        from ..models.pro_shop_order_payment_dto import ProShopOrderPaymentDto # noqa: PLC0415
        from ..models.pro_shop_order_return_dto import ProShopOrderReturnDto # noqa: PLC0415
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

        branch_id: str | Unset = UNSET
        if not isinstance(self.branch_id, Unset):
            branch_id = str(self.branch_id)

        member_id: None | str | Unset
        if isinstance(self.member_id, Unset):
            member_id = UNSET
        elif isinstance(self.member_id, UUID):
            member_id = str(self.member_id)
        else:
            member_id = self.member_id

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

        payment_method: None | str | Unset
        if isinstance(self.payment_method, Unset):
            payment_method = UNSET
        else:
            payment_method = self.payment_method

        subtotal = self.subtotal

        vat_amount = self.vat_amount

        total_amount = self.total_amount

        tendered_amount = self.tendered_amount

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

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

        branch_name: None | str | Unset
        if isinstance(self.branch_name, Unset):
            branch_name = UNSET
        else:
            branch_name = self.branch_name

        member_code: None | str | Unset
        if isinstance(self.member_code, Unset):
            member_code = UNSET
        else:
            member_code = self.member_code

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

        contract_id: None | str | Unset
        if isinstance(self.contract_id, Unset):
            contract_id = UNSET
        elif isinstance(self.contract_id, UUID):
            contract_id = str(self.contract_id)
        else:
            contract_id = self.contract_id

        contract_code: None | str | Unset
        if isinstance(self.contract_code, Unset):
            contract_code = UNSET
        else:
            contract_code = self.contract_code

        discount_type: None | str | Unset
        if isinstance(self.discount_type, Unset):
            discount_type = UNSET
        else:
            discount_type = self.discount_type

        discount_value = self.discount_value

        line_discount_amount = self.line_discount_amount

        order_discount_amount = self.order_discount_amount

        discount_amount = self.discount_amount

        vat_percent = self.vat_percent

        paid_amount = self.paid_amount

        outstanding_amount = self.outstanding_amount

        returned_amount = self.returned_amount

        cancelled_at: None | str | Unset
        if isinstance(self.cancelled_at, Unset):
            cancelled_at = UNSET
        elif isinstance(self.cancelled_at, datetime.datetime):
            cancelled_at = self.cancelled_at.isoformat()
        else:
            cancelled_at = self.cancelled_at

        cancelled_by: None | str | Unset
        if isinstance(self.cancelled_by, Unset):
            cancelled_by = UNSET
        elif isinstance(self.cancelled_by, UUID):
            cancelled_by = str(self.cancelled_by)
        else:
            cancelled_by = self.cancelled_by

        cancelled_by_name: None | str | Unset
        if isinstance(self.cancelled_by_name, Unset):
            cancelled_by_name = UNSET
        else:
            cancelled_by_name = self.cancelled_by_name

        cancel_reason: None | str | Unset
        if isinstance(self.cancel_reason, Unset):
            cancel_reason = UNSET
        else:
            cancel_reason = self.cancel_reason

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

        payments: list[dict[str, Any]] | None | Unset
        if isinstance(self.payments, Unset):
            payments = UNSET
        elif isinstance(self.payments, list):
            payments = []
            for payments_type_0_item_data in self.payments:
                payments_type_0_item = payments_type_0_item_data.to_dict()
                payments.append(payments_type_0_item)


        else:
            payments = self.payments

        returns: list[dict[str, Any]] | None | Unset
        if isinstance(self.returns, Unset):
            returns = UNSET
        elif isinstance(self.returns, list):
            returns = []
            for returns_type_0_item_data in self.returns:
                returns_type_0_item = returns_type_0_item_data.to_dict()
                returns.append(returns_type_0_item)


        else:
            returns = self.returns


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if code is not UNSET:
            field_dict["code"] = code
        if sold_on is not UNSET:
            field_dict["soldOn"] = sold_on
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if member_id is not UNSET:
            field_dict["memberId"] = member_id
        if customer_name is not UNSET:
            field_dict["customerName"] = customer_name
        if customer_phone is not UNSET:
            field_dict["customerPhone"] = customer_phone
        if payment_method is not UNSET:
            field_dict["paymentMethod"] = payment_method
        if subtotal is not UNSET:
            field_dict["subtotal"] = subtotal
        if vat_amount is not UNSET:
            field_dict["vatAmount"] = vat_amount
        if total_amount is not UNSET:
            field_dict["totalAmount"] = total_amount
        if tendered_amount is not UNSET:
            field_dict["tenderedAmount"] = tendered_amount
        if notes is not UNSET:
            field_dict["notes"] = notes
        if sales_sync_status is not UNSET:
            field_dict["salesSyncStatus"] = sales_sync_status
        if sales_order_code is not UNSET:
            field_dict["salesOrderCode"] = sales_order_code
        if items is not UNSET:
            field_dict["items"] = items
        if branch_name is not UNSET:
            field_dict["branchName"] = branch_name
        if member_code is not UNSET:
            field_dict["memberCode"] = member_code
        if staff_id is not UNSET:
            field_dict["staffId"] = staff_id
        if staff_name is not UNSET:
            field_dict["staffName"] = staff_name
        if contract_id is not UNSET:
            field_dict["contractId"] = contract_id
        if contract_code is not UNSET:
            field_dict["contractCode"] = contract_code
        if discount_type is not UNSET:
            field_dict["discountType"] = discount_type
        if discount_value is not UNSET:
            field_dict["discountValue"] = discount_value
        if line_discount_amount is not UNSET:
            field_dict["lineDiscountAmount"] = line_discount_amount
        if order_discount_amount is not UNSET:
            field_dict["orderDiscountAmount"] = order_discount_amount
        if discount_amount is not UNSET:
            field_dict["discountAmount"] = discount_amount
        if vat_percent is not UNSET:
            field_dict["vatPercent"] = vat_percent
        if paid_amount is not UNSET:
            field_dict["paidAmount"] = paid_amount
        if outstanding_amount is not UNSET:
            field_dict["outstandingAmount"] = outstanding_amount
        if returned_amount is not UNSET:
            field_dict["returnedAmount"] = returned_amount
        if cancelled_at is not UNSET:
            field_dict["cancelledAt"] = cancelled_at
        if cancelled_by is not UNSET:
            field_dict["cancelledBy"] = cancelled_by
        if cancelled_by_name is not UNSET:
            field_dict["cancelledByName"] = cancelled_by_name
        if cancel_reason is not UNSET:
            field_dict["cancelReason"] = cancel_reason
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if created_by_name is not UNSET:
            field_dict["createdByName"] = created_by_name
        if payments is not UNSET:
            field_dict["payments"] = payments
        if returns is not UNSET:
            field_dict["returns"] = returns

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pro_shop_order_item_dto import ProShopOrderItemDto # noqa: PLC0415
        from ..models.pro_shop_order_payment_dto import ProShopOrderPaymentDto # noqa: PLC0415
        from ..models.pro_shop_order_return_dto import ProShopOrderReturnDto # noqa: PLC0415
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




        _branch_id = d.pop("branchId", UNSET)
        branch_id: UUID | Unset
        if isinstance(_branch_id,  Unset):
            branch_id = UNSET
        else:
            branch_id = UUID(_branch_id)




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


        def _parse_payment_method(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payment_method = _parse_payment_method(d.pop("paymentMethod", UNSET))


        subtotal = d.pop("subtotal", UNSET)

        vat_amount = d.pop("vatAmount", UNSET)

        total_amount = d.pop("totalAmount", UNSET)

        tendered_amount = d.pop("tenderedAmount", UNSET)

        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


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


        def _parse_items(data: object) -> list[ProShopOrderItemDto] | None | Unset:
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
                    items_type_0_item = ProShopOrderItemDto.from_dict(items_type_0_item_data)



                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ProShopOrderItemDto] | None | Unset, data)

        items = _parse_items(d.pop("items", UNSET))


        def _parse_branch_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        branch_name = _parse_branch_name(d.pop("branchName", UNSET))


        def _parse_member_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        member_code = _parse_member_code(d.pop("memberCode", UNSET))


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


        def _parse_contract_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                contract_id_type_0 = UUID(data)



                return contract_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        contract_id = _parse_contract_id(d.pop("contractId", UNSET))


        def _parse_contract_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contract_code = _parse_contract_code(d.pop("contractCode", UNSET))


        def _parse_discount_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        discount_type = _parse_discount_type(d.pop("discountType", UNSET))


        discount_value = d.pop("discountValue", UNSET)

        line_discount_amount = d.pop("lineDiscountAmount", UNSET)

        order_discount_amount = d.pop("orderDiscountAmount", UNSET)

        discount_amount = d.pop("discountAmount", UNSET)

        vat_percent = d.pop("vatPercent", UNSET)

        paid_amount = d.pop("paidAmount", UNSET)

        outstanding_amount = d.pop("outstandingAmount", UNSET)

        returned_amount = d.pop("returnedAmount", UNSET)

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


        def _parse_cancelled_by(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                cancelled_by_type_0 = UUID(data)



                return cancelled_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        cancelled_by = _parse_cancelled_by(d.pop("cancelledBy", UNSET))


        def _parse_cancelled_by_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cancelled_by_name = _parse_cancelled_by_name(d.pop("cancelledByName", UNSET))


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


        def _parse_payments(data: object) -> list[ProShopOrderPaymentDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                payments_type_0 = []
                _payments_type_0 = data
                for payments_type_0_item_data in (_payments_type_0):
                    payments_type_0_item = ProShopOrderPaymentDto.from_dict(payments_type_0_item_data)



                    payments_type_0.append(payments_type_0_item)

                return payments_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ProShopOrderPaymentDto] | None | Unset, data)

        payments = _parse_payments(d.pop("payments", UNSET))


        def _parse_returns(data: object) -> list[ProShopOrderReturnDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                returns_type_0 = []
                _returns_type_0 = data
                for returns_type_0_item_data in (_returns_type_0):
                    returns_type_0_item = ProShopOrderReturnDto.from_dict(returns_type_0_item_data)



                    returns_type_0.append(returns_type_0_item)

                return returns_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ProShopOrderReturnDto] | None | Unset, data)

        returns = _parse_returns(d.pop("returns", UNSET))


        pro_shop_order_detail_dto = cls(
            id=id,
            code=code,
            sold_on=sold_on,
            branch_id=branch_id,
            member_id=member_id,
            customer_name=customer_name,
            customer_phone=customer_phone,
            payment_method=payment_method,
            subtotal=subtotal,
            vat_amount=vat_amount,
            total_amount=total_amount,
            tendered_amount=tendered_amount,
            notes=notes,
            sales_sync_status=sales_sync_status,
            sales_order_code=sales_order_code,
            items=items,
            branch_name=branch_name,
            member_code=member_code,
            staff_id=staff_id,
            staff_name=staff_name,
            contract_id=contract_id,
            contract_code=contract_code,
            discount_type=discount_type,
            discount_value=discount_value,
            line_discount_amount=line_discount_amount,
            order_discount_amount=order_discount_amount,
            discount_amount=discount_amount,
            vat_percent=vat_percent,
            paid_amount=paid_amount,
            outstanding_amount=outstanding_amount,
            returned_amount=returned_amount,
            cancelled_at=cancelled_at,
            cancelled_by=cancelled_by,
            cancelled_by_name=cancelled_by_name,
            cancel_reason=cancel_reason,
            created_at=created_at,
            created_by=created_by,
            created_by_name=created_by_name,
            payments=payments,
            returns=returns,
        )

        return pro_shop_order_detail_dto

