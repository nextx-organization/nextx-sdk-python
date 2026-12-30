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






T = TypeVar("T", bound="BagStorageRentalSummaryDto")



@_attrs_define
class BagStorageRentalSummaryDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    code: None | str | Unset = UNSET
    """ Mã """
    member_id: None | Unset | UUID = UNSET
    """ Id hội viên """
    customer_name: None | str | Unset = UNSET
    """ Tên khách hàng """
    customer_phone: None | str | Unset = UNSET
    """ Số điện thoại khách """
    locker_location: None | str | Unset = UNSET
    """ Vị trí tủ gửi """
    months: int | Unset = UNSET
    """ Số tháng gửi """
    start_date: datetime.date | Unset = UNSET
    """ Ngày bắt đầu """
    end_date: datetime.date | Unset = UNSET
    """ Ngày kết thúc """
    grand_total: int | Unset = UNSET
    """ Tổng thanh toán, VND """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    quantity: int | Unset = UNSET
    """ Số lượng """
    term_text: None | str | Unset = UNSET
    """ Thời hạn gửi, dạng chữ """
    price_name: None | str | Unset = UNSET
    """ Tên gói gửi túi gậy """
    unit_price: float | Unset = UNSET
    """ Đơn giá, VND """
    discount_amount: int | Unset = UNSET
    """ Tiền giảm giá, VND """
    vat_percent: int | Unset = UNSET
    """ Thuế suất GTGT, % """
    member_code: None | str | Unset = UNSET
    """ Mã hội viên """
    staff_in_id: None | Unset | UUID = UNSET
    """ Id nhân viên nhận gửi """
    staff_out_id: None | Unset | UUID = UNSET
    """ Id nhân viên trả túi """
    receipt_code: None | str | Unset = UNSET
    """ Mã phiếu thu """
    payment_method: None | str | Unset = UNSET
    """ Cách thanh toán """
    notes: None | str | Unset = UNSET
    """ Ghi chú """
    renewal_amount: int | Unset = UNSET
    """ Tiền gia hạn đã gồm thuế, VND, đã nằm trong `grandTotal` """
    renewal_subtotal: int | Unset = UNSET
    """ Tiền gia hạn trước thuế, VND """
    renewal_vat: int | Unset = UNSET
    """ Thuế của phần gia hạn, VND """
    paid_amount: int | Unset = UNSET
    """ Số tiền đã trả, VND """
    debt_amount: int | Unset = UNSET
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

        locker_location: None | str | Unset
        if isinstance(self.locker_location, Unset):
            locker_location = UNSET
        else:
            locker_location = self.locker_location

        months = self.months

        start_date: str | Unset = UNSET
        if not isinstance(self.start_date, Unset):
            start_date = self.start_date.isoformat()

        end_date: str | Unset = UNSET
        if not isinstance(self.end_date, Unset):
            end_date = self.end_date.isoformat()

        grand_total = self.grand_total

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        quantity = self.quantity

        term_text: None | str | Unset
        if isinstance(self.term_text, Unset):
            term_text = UNSET
        else:
            term_text = self.term_text

        price_name: None | str | Unset
        if isinstance(self.price_name, Unset):
            price_name = UNSET
        else:
            price_name = self.price_name

        unit_price = self.unit_price

        discount_amount = self.discount_amount

        vat_percent = self.vat_percent

        member_code: None | str | Unset
        if isinstance(self.member_code, Unset):
            member_code = UNSET
        else:
            member_code = self.member_code

        staff_in_id: None | str | Unset
        if isinstance(self.staff_in_id, Unset):
            staff_in_id = UNSET
        elif isinstance(self.staff_in_id, UUID):
            staff_in_id = str(self.staff_in_id)
        else:
            staff_in_id = self.staff_in_id

        staff_out_id: None | str | Unset
        if isinstance(self.staff_out_id, Unset):
            staff_out_id = UNSET
        elif isinstance(self.staff_out_id, UUID):
            staff_out_id = str(self.staff_out_id)
        else:
            staff_out_id = self.staff_out_id

        receipt_code: None | str | Unset
        if isinstance(self.receipt_code, Unset):
            receipt_code = UNSET
        else:
            receipt_code = self.receipt_code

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

        renewal_amount = self.renewal_amount

        renewal_subtotal = self.renewal_subtotal

        renewal_vat = self.renewal_vat

        paid_amount = self.paid_amount

        debt_amount = self.debt_amount


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if code is not UNSET:
            field_dict["code"] = code
        if member_id is not UNSET:
            field_dict["memberId"] = member_id
        if customer_name is not UNSET:
            field_dict["customerName"] = customer_name
        if customer_phone is not UNSET:
            field_dict["customerPhone"] = customer_phone
        if locker_location is not UNSET:
            field_dict["lockerLocation"] = locker_location
        if months is not UNSET:
            field_dict["months"] = months
        if start_date is not UNSET:
            field_dict["startDate"] = start_date
        if end_date is not UNSET:
            field_dict["endDate"] = end_date
        if grand_total is not UNSET:
            field_dict["grandTotal"] = grand_total
        if status is not UNSET:
            field_dict["status"] = status
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if term_text is not UNSET:
            field_dict["termText"] = term_text
        if price_name is not UNSET:
            field_dict["priceName"] = price_name
        if unit_price is not UNSET:
            field_dict["unitPrice"] = unit_price
        if discount_amount is not UNSET:
            field_dict["discountAmount"] = discount_amount
        if vat_percent is not UNSET:
            field_dict["vatPercent"] = vat_percent
        if member_code is not UNSET:
            field_dict["memberCode"] = member_code
        if staff_in_id is not UNSET:
            field_dict["staffInId"] = staff_in_id
        if staff_out_id is not UNSET:
            field_dict["staffOutId"] = staff_out_id
        if receipt_code is not UNSET:
            field_dict["receiptCode"] = receipt_code
        if payment_method is not UNSET:
            field_dict["paymentMethod"] = payment_method
        if notes is not UNSET:
            field_dict["notes"] = notes
        if renewal_amount is not UNSET:
            field_dict["renewalAmount"] = renewal_amount
        if renewal_subtotal is not UNSET:
            field_dict["renewalSubtotal"] = renewal_subtotal
        if renewal_vat is not UNSET:
            field_dict["renewalVat"] = renewal_vat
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


        def _parse_locker_location(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        locker_location = _parse_locker_location(d.pop("lockerLocation", UNSET))


        months = d.pop("months", UNSET)

        _start_date = d.pop("startDate", UNSET)
        start_date: datetime.date | Unset
        if isinstance(_start_date,  Unset):
            start_date = UNSET
        else:
            start_date = datetime.date.fromisoformat(_start_date)




        _end_date = d.pop("endDate", UNSET)
        end_date: datetime.date | Unset
        if isinstance(_end_date,  Unset):
            end_date = UNSET
        else:
            end_date = datetime.date.fromisoformat(_end_date)




        grand_total = d.pop("grandTotal", UNSET)

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        quantity = d.pop("quantity", UNSET)

        def _parse_term_text(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        term_text = _parse_term_text(d.pop("termText", UNSET))


        def _parse_price_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        price_name = _parse_price_name(d.pop("priceName", UNSET))


        unit_price = d.pop("unitPrice", UNSET)

        discount_amount = d.pop("discountAmount", UNSET)

        vat_percent = d.pop("vatPercent", UNSET)

        def _parse_member_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        member_code = _parse_member_code(d.pop("memberCode", UNSET))


        def _parse_staff_in_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                staff_in_id_type_0 = UUID(data)



                return staff_in_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        staff_in_id = _parse_staff_in_id(d.pop("staffInId", UNSET))


        def _parse_staff_out_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                staff_out_id_type_0 = UUID(data)



                return staff_out_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        staff_out_id = _parse_staff_out_id(d.pop("staffOutId", UNSET))


        def _parse_receipt_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        receipt_code = _parse_receipt_code(d.pop("receiptCode", UNSET))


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


        renewal_amount = d.pop("renewalAmount", UNSET)

        renewal_subtotal = d.pop("renewalSubtotal", UNSET)

        renewal_vat = d.pop("renewalVat", UNSET)

        paid_amount = d.pop("paidAmount", UNSET)

        debt_amount = d.pop("debtAmount", UNSET)

        bag_storage_rental_summary_dto = cls(
            id=id,
            code=code,
            member_id=member_id,
            customer_name=customer_name,
            customer_phone=customer_phone,
            locker_location=locker_location,
            months=months,
            start_date=start_date,
            end_date=end_date,
            grand_total=grand_total,
            status=status,
            created_at=created_at,
            quantity=quantity,
            term_text=term_text,
            price_name=price_name,
            unit_price=unit_price,
            discount_amount=discount_amount,
            vat_percent=vat_percent,
            member_code=member_code,
            staff_in_id=staff_in_id,
            staff_out_id=staff_out_id,
            receipt_code=receipt_code,
            payment_method=payment_method,
            notes=notes,
            renewal_amount=renewal_amount,
            renewal_subtotal=renewal_subtotal,
            renewal_vat=renewal_vat,
            paid_amount=paid_amount,
            debt_amount=debt_amount,
        )

        return bag_storage_rental_summary_dto

