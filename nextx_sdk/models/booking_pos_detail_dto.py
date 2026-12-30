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
  from ..models.teetime_booking_addon_dto import TeetimeBookingAddonDto
  from ..models.teetime_guest_dto import TeetimeGuestDto
  from ..models.teetime_slot_brief_dto import TeetimeSlotBriefDto





T = TypeVar("T", bound="BookingPosDetailDto")



@_attrs_define
class BookingPosDetailDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    booking_code: None | str | Unset = UNSET
    """ Mã đặt chỗ """
    slot: TeetimeSlotBriefDto | Unset = UNSET
    primary_member_id: None | Unset | UUID = UNSET
    """ Id hội viên đứng tên """
    primary_member_code: None | str | Unset = UNSET
    """ Mã hội viên đặt chỗ """
    primary_member_name: None | str | Unset = UNSET
    """ Tên hội viên đứng tên """
    customer_name_snapshot: None | str | Unset = UNSET
    """ Tên khách lúc đặt """
    customer_phone_snapshot: None | str | Unset = UNSET
    """ Số điện thoại lúc đặt """
    guests: list[TeetimeGuestDto] | None | Unset = UNSET
    """ Khách mời """
    addons: list[TeetimeBookingAddonDto] | None | Unset = UNSET
    """ Các dịch vụ thêm """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    pricing_tier_code: None | str | Unset = UNSET
    """ Mã bậc giá """
    green_fee_snapshot: float | Unset = UNSET
    """ Phí sân lúc đặt, VND """
    caddie_fee_snapshot: float | Unset = UNSET
    """ Phí caddie lúc đặt, VND """
    buggy_fee_snapshot: float | Unset = UNSET
    """ Phí xe điện lúc đặt, VND """
    unit_price: float | Unset = UNSET
    """ Đơn giá, VND """
    quantity: int | Unset = UNSET
    """ Số lượng """
    subtotal: int | Unset = UNSET
    """ Tạm tính, VND """
    addon_total: int | Unset = UNSET
    """ Tiền dịch vụ thêm, VND """
    voucher_code: None | str | Unset = UNSET
    """ Mã giảm giá đã dùng """
    voucher_discount: int | Unset = UNSET
    """ Tiền giảm theo mã, VND """
    discount_amount: int | Unset = UNSET
    """ Tiền giảm giá, VND """
    vat_percent: int | Unset = UNSET
    """ Thuế suất GTGT, % """
    vat_amount: int | Unset = UNSET
    """ Tiền thuế GTGT, VND """
    grand_total: int | Unset = UNSET
    """ Tổng thanh toán, VND """
    receipt_id: None | Unset | UUID = UNSET
    """ Id phiếu thu """
    staff_id: None | Unset | UUID = UNSET
    """ Id nhân viên """
    reschedule_count: int | Unset = UNSET
    """ Số lần đổi giờ """
    refund_percent: int | Unset = UNSET
    """ Tỷ lệ hoàn, % """
    activated_immediately: bool | Unset = UNSET
    """ Lượt được dùng ngay khi bán hay không """
    checked_out: bool | Unset = UNSET
    """ Khách đã ra về chưa """
    notes: None | str | Unset = UNSET
    """ Ghi chú """
    checkin_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm khách đến """
    completed_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm hoàn tất """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """





    def to_dict(self) -> dict[str, Any]:
        from ..models.teetime_booking_addon_dto import TeetimeBookingAddonDto # noqa: PLC0415
        from ..models.teetime_guest_dto import TeetimeGuestDto # noqa: PLC0415
        from ..models.teetime_slot_brief_dto import TeetimeSlotBriefDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        booking_code: None | str | Unset
        if isinstance(self.booking_code, Unset):
            booking_code = UNSET
        else:
            booking_code = self.booking_code

        slot: dict[str, Any] | Unset = UNSET
        if not isinstance(self.slot, Unset):
            slot = self.slot.to_dict()

        primary_member_id: None | str | Unset
        if isinstance(self.primary_member_id, Unset):
            primary_member_id = UNSET
        elif isinstance(self.primary_member_id, UUID):
            primary_member_id = str(self.primary_member_id)
        else:
            primary_member_id = self.primary_member_id

        primary_member_code: None | str | Unset
        if isinstance(self.primary_member_code, Unset):
            primary_member_code = UNSET
        else:
            primary_member_code = self.primary_member_code

        primary_member_name: None | str | Unset
        if isinstance(self.primary_member_name, Unset):
            primary_member_name = UNSET
        else:
            primary_member_name = self.primary_member_name

        customer_name_snapshot: None | str | Unset
        if isinstance(self.customer_name_snapshot, Unset):
            customer_name_snapshot = UNSET
        else:
            customer_name_snapshot = self.customer_name_snapshot

        customer_phone_snapshot: None | str | Unset
        if isinstance(self.customer_phone_snapshot, Unset):
            customer_phone_snapshot = UNSET
        else:
            customer_phone_snapshot = self.customer_phone_snapshot

        guests: list[dict[str, Any]] | None | Unset
        if isinstance(self.guests, Unset):
            guests = UNSET
        elif isinstance(self.guests, list):
            guests = []
            for guests_type_0_item_data in self.guests:
                guests_type_0_item = guests_type_0_item_data.to_dict()
                guests.append(guests_type_0_item)


        else:
            guests = self.guests

        addons: list[dict[str, Any]] | None | Unset
        if isinstance(self.addons, Unset):
            addons = UNSET
        elif isinstance(self.addons, list):
            addons = []
            for addons_type_0_item_data in self.addons:
                addons_type_0_item = addons_type_0_item_data.to_dict()
                addons.append(addons_type_0_item)


        else:
            addons = self.addons

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        pricing_tier_code: None | str | Unset
        if isinstance(self.pricing_tier_code, Unset):
            pricing_tier_code = UNSET
        else:
            pricing_tier_code = self.pricing_tier_code

        green_fee_snapshot = self.green_fee_snapshot

        caddie_fee_snapshot = self.caddie_fee_snapshot

        buggy_fee_snapshot = self.buggy_fee_snapshot

        unit_price = self.unit_price

        quantity = self.quantity

        subtotal = self.subtotal

        addon_total = self.addon_total

        voucher_code: None | str | Unset
        if isinstance(self.voucher_code, Unset):
            voucher_code = UNSET
        else:
            voucher_code = self.voucher_code

        voucher_discount = self.voucher_discount

        discount_amount = self.discount_amount

        vat_percent = self.vat_percent

        vat_amount = self.vat_amount

        grand_total = self.grand_total

        receipt_id: None | str | Unset
        if isinstance(self.receipt_id, Unset):
            receipt_id = UNSET
        elif isinstance(self.receipt_id, UUID):
            receipt_id = str(self.receipt_id)
        else:
            receipt_id = self.receipt_id

        staff_id: None | str | Unset
        if isinstance(self.staff_id, Unset):
            staff_id = UNSET
        elif isinstance(self.staff_id, UUID):
            staff_id = str(self.staff_id)
        else:
            staff_id = self.staff_id

        reschedule_count = self.reschedule_count

        refund_percent = self.refund_percent

        activated_immediately = self.activated_immediately

        checked_out = self.checked_out

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        checkin_at: None | str | Unset
        if isinstance(self.checkin_at, Unset):
            checkin_at = UNSET
        elif isinstance(self.checkin_at, datetime.datetime):
            checkin_at = self.checkin_at.isoformat()
        else:
            checkin_at = self.checkin_at

        completed_at: None | str | Unset
        if isinstance(self.completed_at, Unset):
            completed_at = UNSET
        elif isinstance(self.completed_at, datetime.datetime):
            completed_at = self.completed_at.isoformat()
        else:
            completed_at = self.completed_at

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if booking_code is not UNSET:
            field_dict["bookingCode"] = booking_code
        if slot is not UNSET:
            field_dict["slot"] = slot
        if primary_member_id is not UNSET:
            field_dict["primaryMemberId"] = primary_member_id
        if primary_member_code is not UNSET:
            field_dict["primaryMemberCode"] = primary_member_code
        if primary_member_name is not UNSET:
            field_dict["primaryMemberName"] = primary_member_name
        if customer_name_snapshot is not UNSET:
            field_dict["customerNameSnapshot"] = customer_name_snapshot
        if customer_phone_snapshot is not UNSET:
            field_dict["customerPhoneSnapshot"] = customer_phone_snapshot
        if guests is not UNSET:
            field_dict["guests"] = guests
        if addons is not UNSET:
            field_dict["addons"] = addons
        if status is not UNSET:
            field_dict["status"] = status
        if pricing_tier_code is not UNSET:
            field_dict["pricingTierCode"] = pricing_tier_code
        if green_fee_snapshot is not UNSET:
            field_dict["greenFeeSnapshot"] = green_fee_snapshot
        if caddie_fee_snapshot is not UNSET:
            field_dict["caddieFeeSnapshot"] = caddie_fee_snapshot
        if buggy_fee_snapshot is not UNSET:
            field_dict["buggyFeeSnapshot"] = buggy_fee_snapshot
        if unit_price is not UNSET:
            field_dict["unitPrice"] = unit_price
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if subtotal is not UNSET:
            field_dict["subtotal"] = subtotal
        if addon_total is not UNSET:
            field_dict["addonTotal"] = addon_total
        if voucher_code is not UNSET:
            field_dict["voucherCode"] = voucher_code
        if voucher_discount is not UNSET:
            field_dict["voucherDiscount"] = voucher_discount
        if discount_amount is not UNSET:
            field_dict["discountAmount"] = discount_amount
        if vat_percent is not UNSET:
            field_dict["vatPercent"] = vat_percent
        if vat_amount is not UNSET:
            field_dict["vatAmount"] = vat_amount
        if grand_total is not UNSET:
            field_dict["grandTotal"] = grand_total
        if receipt_id is not UNSET:
            field_dict["receiptId"] = receipt_id
        if staff_id is not UNSET:
            field_dict["staffId"] = staff_id
        if reschedule_count is not UNSET:
            field_dict["rescheduleCount"] = reschedule_count
        if refund_percent is not UNSET:
            field_dict["refundPercent"] = refund_percent
        if activated_immediately is not UNSET:
            field_dict["activatedImmediately"] = activated_immediately
        if checked_out is not UNSET:
            field_dict["checkedOut"] = checked_out
        if notes is not UNSET:
            field_dict["notes"] = notes
        if checkin_at is not UNSET:
            field_dict["checkinAt"] = checkin_at
        if completed_at is not UNSET:
            field_dict["completedAt"] = completed_at
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.teetime_booking_addon_dto import TeetimeBookingAddonDto # noqa: PLC0415
        from ..models.teetime_guest_dto import TeetimeGuestDto # noqa: PLC0415
        from ..models.teetime_slot_brief_dto import TeetimeSlotBriefDto # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_booking_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        booking_code = _parse_booking_code(d.pop("bookingCode", UNSET))


        _slot = d.pop("slot", UNSET)
        slot: TeetimeSlotBriefDto | Unset
        if isinstance(_slot,  Unset):
            slot = UNSET
        else:
            slot = TeetimeSlotBriefDto.from_dict(_slot)




        def _parse_primary_member_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                primary_member_id_type_0 = UUID(data)



                return primary_member_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        primary_member_id = _parse_primary_member_id(d.pop("primaryMemberId", UNSET))


        def _parse_primary_member_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        primary_member_code = _parse_primary_member_code(d.pop("primaryMemberCode", UNSET))


        def _parse_primary_member_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        primary_member_name = _parse_primary_member_name(d.pop("primaryMemberName", UNSET))


        def _parse_customer_name_snapshot(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        customer_name_snapshot = _parse_customer_name_snapshot(d.pop("customerNameSnapshot", UNSET))


        def _parse_customer_phone_snapshot(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        customer_phone_snapshot = _parse_customer_phone_snapshot(d.pop("customerPhoneSnapshot", UNSET))


        def _parse_guests(data: object) -> list[TeetimeGuestDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                guests_type_0 = []
                _guests_type_0 = data
                for guests_type_0_item_data in (_guests_type_0):
                    guests_type_0_item = TeetimeGuestDto.from_dict(guests_type_0_item_data)



                    guests_type_0.append(guests_type_0_item)

                return guests_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TeetimeGuestDto] | None | Unset, data)

        guests = _parse_guests(d.pop("guests", UNSET))


        def _parse_addons(data: object) -> list[TeetimeBookingAddonDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                addons_type_0 = []
                _addons_type_0 = data
                for addons_type_0_item_data in (_addons_type_0):
                    addons_type_0_item = TeetimeBookingAddonDto.from_dict(addons_type_0_item_data)



                    addons_type_0.append(addons_type_0_item)

                return addons_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TeetimeBookingAddonDto] | None | Unset, data)

        addons = _parse_addons(d.pop("addons", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_pricing_tier_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pricing_tier_code = _parse_pricing_tier_code(d.pop("pricingTierCode", UNSET))


        green_fee_snapshot = d.pop("greenFeeSnapshot", UNSET)

        caddie_fee_snapshot = d.pop("caddieFeeSnapshot", UNSET)

        buggy_fee_snapshot = d.pop("buggyFeeSnapshot", UNSET)

        unit_price = d.pop("unitPrice", UNSET)

        quantity = d.pop("quantity", UNSET)

        subtotal = d.pop("subtotal", UNSET)

        addon_total = d.pop("addonTotal", UNSET)

        def _parse_voucher_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        voucher_code = _parse_voucher_code(d.pop("voucherCode", UNSET))


        voucher_discount = d.pop("voucherDiscount", UNSET)

        discount_amount = d.pop("discountAmount", UNSET)

        vat_percent = d.pop("vatPercent", UNSET)

        vat_amount = d.pop("vatAmount", UNSET)

        grand_total = d.pop("grandTotal", UNSET)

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


        reschedule_count = d.pop("rescheduleCount", UNSET)

        refund_percent = d.pop("refundPercent", UNSET)

        activated_immediately = d.pop("activatedImmediately", UNSET)

        checked_out = d.pop("checkedOut", UNSET)

        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        def _parse_checkin_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                checkin_at_type_0 = datetime.datetime.fromisoformat(data)



                return checkin_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        checkin_at = _parse_checkin_at(d.pop("checkinAt", UNSET))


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


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        booking_pos_detail_dto = cls(
            id=id,
            booking_code=booking_code,
            slot=slot,
            primary_member_id=primary_member_id,
            primary_member_code=primary_member_code,
            primary_member_name=primary_member_name,
            customer_name_snapshot=customer_name_snapshot,
            customer_phone_snapshot=customer_phone_snapshot,
            guests=guests,
            addons=addons,
            status=status,
            pricing_tier_code=pricing_tier_code,
            green_fee_snapshot=green_fee_snapshot,
            caddie_fee_snapshot=caddie_fee_snapshot,
            buggy_fee_snapshot=buggy_fee_snapshot,
            unit_price=unit_price,
            quantity=quantity,
            subtotal=subtotal,
            addon_total=addon_total,
            voucher_code=voucher_code,
            voucher_discount=voucher_discount,
            discount_amount=discount_amount,
            vat_percent=vat_percent,
            vat_amount=vat_amount,
            grand_total=grand_total,
            receipt_id=receipt_id,
            staff_id=staff_id,
            reschedule_count=reschedule_count,
            refund_percent=refund_percent,
            activated_immediately=activated_immediately,
            checked_out=checked_out,
            notes=notes,
            checkin_at=checkin_at,
            completed_at=completed_at,
            created_at=created_at,
        )

        return booking_pos_detail_dto

