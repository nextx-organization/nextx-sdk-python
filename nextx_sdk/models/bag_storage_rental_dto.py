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
  from ..models.bag_storage_receipt_dto import BagStorageReceiptDto





T = TypeVar("T", bound="BagStorageRentalDto")



@_attrs_define
class BagStorageRentalDto:
    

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
    item_description: None | str | Unset = UNSET
    """ Mô tả đồ gửi """
    price_id: None | Unset | UUID = UNSET
    """ Id gói gửi túi gậy """
    unit_price_per_month: float | Unset = UNSET
    """ Đơn giá mỗi tháng, VND """
    months: int | Unset = UNSET
    """ Số tháng gửi """
    start_date: datetime.date | Unset = UNSET
    """ Ngày bắt đầu """
    end_date: datetime.date | Unset = UNSET
    """ Ngày kết thúc """
    discount_kind: None | str | Unset = UNSET
    """ Kiểu giảm """
    discount_percent: int | Unset = UNSET
    """ Phần trăm giảm giá """
    discount_amount: int | Unset = UNSET
    """ Tiền giảm giá, VND """
    vat_percent: int | Unset = UNSET
    """ Thuế suất GTGT, % """
    subtotal: int | Unset = UNSET
    """ Tạm tính, VND """
    vat_amount: int | Unset = UNSET
    """ Tiền thuế GTGT, VND """
    grand_total: int | Unset = UNSET
    """ Tổng thanh toán, VND """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    retrieved_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm khách lấy đồ """
    staff_in_id: None | Unset | UUID = UNSET
    """ Id nhân viên nhận gửi """
    staff_out_id: None | Unset | UUID = UNSET
    """ Id nhân viên trả túi """
    receipt_id: None | Unset | UUID = UNSET
    """ Id phiếu thu """
    notes: None | str | Unset = UNSET
    """ Ghi chú """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    quantity: int | Unset = UNSET
    """ Số lượng """
    term_text: None | str | Unset = UNSET
    """ Thời hạn gửi, dạng chữ """
    branch_id: None | Unset | UUID = UNSET
    """ Id chi nhánh """
    renewal_amount: int | Unset = UNSET
    """ Tiền gia hạn đã gồm thuế, VND, đã nằm trong `grandTotal` """
    paid_amount: int | Unset = UNSET
    """ Số tiền đã trả, VND """
    debt_amount: int | Unset = UNSET
    """ Số tiền còn nợ, VND """
    receipts: list[BagStorageReceiptDto] | None | Unset = UNSET
    """ Các phiếu thu """





    def to_dict(self) -> dict[str, Any]:
        from ..models.bag_storage_receipt_dto import BagStorageReceiptDto # noqa: PLC0415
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

        item_description: None | str | Unset
        if isinstance(self.item_description, Unset):
            item_description = UNSET
        else:
            item_description = self.item_description

        price_id: None | str | Unset
        if isinstance(self.price_id, Unset):
            price_id = UNSET
        elif isinstance(self.price_id, UUID):
            price_id = str(self.price_id)
        else:
            price_id = self.price_id

        unit_price_per_month = self.unit_price_per_month

        months = self.months

        start_date: str | Unset = UNSET
        if not isinstance(self.start_date, Unset):
            start_date = self.start_date.isoformat()

        end_date: str | Unset = UNSET
        if not isinstance(self.end_date, Unset):
            end_date = self.end_date.isoformat()

        discount_kind: None | str | Unset
        if isinstance(self.discount_kind, Unset):
            discount_kind = UNSET
        else:
            discount_kind = self.discount_kind

        discount_percent = self.discount_percent

        discount_amount = self.discount_amount

        vat_percent = self.vat_percent

        subtotal = self.subtotal

        vat_amount = self.vat_amount

        grand_total = self.grand_total

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        retrieved_at: None | str | Unset
        if isinstance(self.retrieved_at, Unset):
            retrieved_at = UNSET
        elif isinstance(self.retrieved_at, datetime.datetime):
            retrieved_at = self.retrieved_at.isoformat()
        else:
            retrieved_at = self.retrieved_at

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

        receipt_id: None | str | Unset
        if isinstance(self.receipt_id, Unset):
            receipt_id = UNSET
        elif isinstance(self.receipt_id, UUID):
            receipt_id = str(self.receipt_id)
        else:
            receipt_id = self.receipt_id

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        quantity = self.quantity

        term_text: None | str | Unset
        if isinstance(self.term_text, Unset):
            term_text = UNSET
        else:
            term_text = self.term_text

        branch_id: None | str | Unset
        if isinstance(self.branch_id, Unset):
            branch_id = UNSET
        elif isinstance(self.branch_id, UUID):
            branch_id = str(self.branch_id)
        else:
            branch_id = self.branch_id

        renewal_amount = self.renewal_amount

        paid_amount = self.paid_amount

        debt_amount = self.debt_amount

        receipts: list[dict[str, Any]] | None | Unset
        if isinstance(self.receipts, Unset):
            receipts = UNSET
        elif isinstance(self.receipts, list):
            receipts = []
            for receipts_type_0_item_data in self.receipts:
                receipts_type_0_item = receipts_type_0_item_data.to_dict()
                receipts.append(receipts_type_0_item)


        else:
            receipts = self.receipts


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
        if item_description is not UNSET:
            field_dict["itemDescription"] = item_description
        if price_id is not UNSET:
            field_dict["priceId"] = price_id
        if unit_price_per_month is not UNSET:
            field_dict["unitPricePerMonth"] = unit_price_per_month
        if months is not UNSET:
            field_dict["months"] = months
        if start_date is not UNSET:
            field_dict["startDate"] = start_date
        if end_date is not UNSET:
            field_dict["endDate"] = end_date
        if discount_kind is not UNSET:
            field_dict["discountKind"] = discount_kind
        if discount_percent is not UNSET:
            field_dict["discountPercent"] = discount_percent
        if discount_amount is not UNSET:
            field_dict["discountAmount"] = discount_amount
        if vat_percent is not UNSET:
            field_dict["vatPercent"] = vat_percent
        if subtotal is not UNSET:
            field_dict["subtotal"] = subtotal
        if vat_amount is not UNSET:
            field_dict["vatAmount"] = vat_amount
        if grand_total is not UNSET:
            field_dict["grandTotal"] = grand_total
        if status is not UNSET:
            field_dict["status"] = status
        if retrieved_at is not UNSET:
            field_dict["retrievedAt"] = retrieved_at
        if staff_in_id is not UNSET:
            field_dict["staffInId"] = staff_in_id
        if staff_out_id is not UNSET:
            field_dict["staffOutId"] = staff_out_id
        if receipt_id is not UNSET:
            field_dict["receiptId"] = receipt_id
        if notes is not UNSET:
            field_dict["notes"] = notes
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if term_text is not UNSET:
            field_dict["termText"] = term_text
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if renewal_amount is not UNSET:
            field_dict["renewalAmount"] = renewal_amount
        if paid_amount is not UNSET:
            field_dict["paidAmount"] = paid_amount
        if debt_amount is not UNSET:
            field_dict["debtAmount"] = debt_amount
        if receipts is not UNSET:
            field_dict["receipts"] = receipts

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.bag_storage_receipt_dto import BagStorageReceiptDto # noqa: PLC0415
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


        def _parse_item_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        item_description = _parse_item_description(d.pop("itemDescription", UNSET))


        def _parse_price_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                price_id_type_0 = UUID(data)



                return price_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        price_id = _parse_price_id(d.pop("priceId", UNSET))


        unit_price_per_month = d.pop("unitPricePerMonth", UNSET)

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




        def _parse_discount_kind(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        discount_kind = _parse_discount_kind(d.pop("discountKind", UNSET))


        discount_percent = d.pop("discountPercent", UNSET)

        discount_amount = d.pop("discountAmount", UNSET)

        vat_percent = d.pop("vatPercent", UNSET)

        subtotal = d.pop("subtotal", UNSET)

        vat_amount = d.pop("vatAmount", UNSET)

        grand_total = d.pop("grandTotal", UNSET)

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_retrieved_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                retrieved_at_type_0 = datetime.datetime.fromisoformat(data)



                return retrieved_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        retrieved_at = _parse_retrieved_at(d.pop("retrievedAt", UNSET))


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


        def _parse_receipt_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                receipt_id_type_0 = UUID(data)



                return receipt_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        receipt_id = _parse_receipt_id(d.pop("receiptId", UNSET))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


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


        renewal_amount = d.pop("renewalAmount", UNSET)

        paid_amount = d.pop("paidAmount", UNSET)

        debt_amount = d.pop("debtAmount", UNSET)

        def _parse_receipts(data: object) -> list[BagStorageReceiptDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                receipts_type_0 = []
                _receipts_type_0 = data
                for receipts_type_0_item_data in (_receipts_type_0):
                    receipts_type_0_item = BagStorageReceiptDto.from_dict(receipts_type_0_item_data)



                    receipts_type_0.append(receipts_type_0_item)

                return receipts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[BagStorageReceiptDto] | None | Unset, data)

        receipts = _parse_receipts(d.pop("receipts", UNSET))


        bag_storage_rental_dto = cls(
            id=id,
            code=code,
            member_id=member_id,
            customer_name=customer_name,
            customer_phone=customer_phone,
            locker_location=locker_location,
            item_description=item_description,
            price_id=price_id,
            unit_price_per_month=unit_price_per_month,
            months=months,
            start_date=start_date,
            end_date=end_date,
            discount_kind=discount_kind,
            discount_percent=discount_percent,
            discount_amount=discount_amount,
            vat_percent=vat_percent,
            subtotal=subtotal,
            vat_amount=vat_amount,
            grand_total=grand_total,
            status=status,
            retrieved_at=retrieved_at,
            staff_in_id=staff_in_id,
            staff_out_id=staff_out_id,
            receipt_id=receipt_id,
            notes=notes,
            created_at=created_at,
            quantity=quantity,
            term_text=term_text,
            branch_id=branch_id,
            renewal_amount=renewal_amount,
            paid_amount=paid_amount,
            debt_amount=debt_amount,
            receipts=receipts,
        )

        return bag_storage_rental_dto

