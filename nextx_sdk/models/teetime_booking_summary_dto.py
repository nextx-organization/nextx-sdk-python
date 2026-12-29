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






T = TypeVar("T", bound="TeetimeBookingSummaryDto")



@_attrs_define
class TeetimeBookingSummaryDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    booking_code: None | str | Unset = UNSET
    """ Mã đặt chỗ """
    slot_id: UUID | Unset = UNSET
    """ Id khung giờ """
    slot_date: datetime.date | Unset = UNSET
    """ Ngày chơi """
    start_time: str | Unset = UNSET
    """ Giờ bắt đầu """
    end_time: str | Unset = UNSET
    """ Giờ kết thúc """
    zone_name: None | str | Unset = UNSET
    """ Tên khu vực """
    primary_member_id: UUID | Unset = UNSET
    """ Id hội viên đứng tên """
    primary_member_name: None | str | Unset = UNSET
    """ Tên hội viên đứng tên """
    guest_count: int | Unset = UNSET
    """ Số khách """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    total_amount: int | Unset = UNSET
    """ Tổng tiền, VND """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    customer_name_snapshot: None | str | Unset = UNSET
    """ Tên khách lúc đặt """
    customer_phone_snapshot: None | str | Unset = UNSET
    """ Số điện thoại lúc đặt """
    pricing_tier_code: None | str | Unset = UNSET
    """ Mã bậc giá """
    grand_total_snapshot: int | Unset = UNSET
    """ Tổng tiền lúc đặt, VND """
    reschedule_count: int | Unset = UNSET
    """ Số lần đổi giờ """
    checked_out: bool | Unset = UNSET
    """ Đã ra """
    refund_percent_snapshot: int | Unset = UNSET
    """ Tỷ lệ hoàn tiền lúc đặt, % """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        booking_code: None | str | Unset
        if isinstance(self.booking_code, Unset):
            booking_code = UNSET
        else:
            booking_code = self.booking_code

        slot_id: str | Unset = UNSET
        if not isinstance(self.slot_id, Unset):
            slot_id = str(self.slot_id)

        slot_date: str | Unset = UNSET
        if not isinstance(self.slot_date, Unset):
            slot_date = self.slot_date.isoformat()

        start_time = self.start_time

        end_time = self.end_time

        zone_name: None | str | Unset
        if isinstance(self.zone_name, Unset):
            zone_name = UNSET
        else:
            zone_name = self.zone_name

        primary_member_id: str | Unset = UNSET
        if not isinstance(self.primary_member_id, Unset):
            primary_member_id = str(self.primary_member_id)

        primary_member_name: None | str | Unset
        if isinstance(self.primary_member_name, Unset):
            primary_member_name = UNSET
        else:
            primary_member_name = self.primary_member_name

        guest_count = self.guest_count

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        total_amount = self.total_amount

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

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

        pricing_tier_code: None | str | Unset
        if isinstance(self.pricing_tier_code, Unset):
            pricing_tier_code = UNSET
        else:
            pricing_tier_code = self.pricing_tier_code

        grand_total_snapshot = self.grand_total_snapshot

        reschedule_count = self.reschedule_count

        checked_out = self.checked_out

        refund_percent_snapshot = self.refund_percent_snapshot


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if booking_code is not UNSET:
            field_dict["bookingCode"] = booking_code
        if slot_id is not UNSET:
            field_dict["slotId"] = slot_id
        if slot_date is not UNSET:
            field_dict["slotDate"] = slot_date
        if start_time is not UNSET:
            field_dict["startTime"] = start_time
        if end_time is not UNSET:
            field_dict["endTime"] = end_time
        if zone_name is not UNSET:
            field_dict["zoneName"] = zone_name
        if primary_member_id is not UNSET:
            field_dict["primaryMemberId"] = primary_member_id
        if primary_member_name is not UNSET:
            field_dict["primaryMemberName"] = primary_member_name
        if guest_count is not UNSET:
            field_dict["guestCount"] = guest_count
        if status is not UNSET:
            field_dict["status"] = status
        if total_amount is not UNSET:
            field_dict["totalAmount"] = total_amount
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if customer_name_snapshot is not UNSET:
            field_dict["customerNameSnapshot"] = customer_name_snapshot
        if customer_phone_snapshot is not UNSET:
            field_dict["customerPhoneSnapshot"] = customer_phone_snapshot
        if pricing_tier_code is not UNSET:
            field_dict["pricingTierCode"] = pricing_tier_code
        if grand_total_snapshot is not UNSET:
            field_dict["grandTotalSnapshot"] = grand_total_snapshot
        if reschedule_count is not UNSET:
            field_dict["rescheduleCount"] = reschedule_count
        if checked_out is not UNSET:
            field_dict["checkedOut"] = checked_out
        if refund_percent_snapshot is not UNSET:
            field_dict["refundPercentSnapshot"] = refund_percent_snapshot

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




        def _parse_booking_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        booking_code = _parse_booking_code(d.pop("bookingCode", UNSET))


        _slot_id = d.pop("slotId", UNSET)
        slot_id: UUID | Unset
        if isinstance(_slot_id,  Unset):
            slot_id = UNSET
        else:
            slot_id = UUID(_slot_id)




        _slot_date = d.pop("slotDate", UNSET)
        slot_date: datetime.date | Unset
        if isinstance(_slot_date,  Unset):
            slot_date = UNSET
        else:
            slot_date = datetime.date.fromisoformat(_slot_date)




        start_time = d.pop("startTime", UNSET)

        end_time = d.pop("endTime", UNSET)

        def _parse_zone_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        zone_name = _parse_zone_name(d.pop("zoneName", UNSET))


        _primary_member_id = d.pop("primaryMemberId", UNSET)
        primary_member_id: UUID | Unset
        if isinstance(_primary_member_id,  Unset):
            primary_member_id = UNSET
        else:
            primary_member_id = UUID(_primary_member_id)




        def _parse_primary_member_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        primary_member_name = _parse_primary_member_name(d.pop("primaryMemberName", UNSET))


        guest_count = d.pop("guestCount", UNSET)

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        total_amount = d.pop("totalAmount", UNSET)

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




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


        def _parse_pricing_tier_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pricing_tier_code = _parse_pricing_tier_code(d.pop("pricingTierCode", UNSET))


        grand_total_snapshot = d.pop("grandTotalSnapshot", UNSET)

        reschedule_count = d.pop("rescheduleCount", UNSET)

        checked_out = d.pop("checkedOut", UNSET)

        refund_percent_snapshot = d.pop("refundPercentSnapshot", UNSET)

        teetime_booking_summary_dto = cls(
            id=id,
            booking_code=booking_code,
            slot_id=slot_id,
            slot_date=slot_date,
            start_time=start_time,
            end_time=end_time,
            zone_name=zone_name,
            primary_member_id=primary_member_id,
            primary_member_name=primary_member_name,
            guest_count=guest_count,
            status=status,
            total_amount=total_amount,
            created_at=created_at,
            customer_name_snapshot=customer_name_snapshot,
            customer_phone_snapshot=customer_phone_snapshot,
            pricing_tier_code=pricing_tier_code,
            grand_total_snapshot=grand_total_snapshot,
            reschedule_count=reschedule_count,
            checked_out=checked_out,
            refund_percent_snapshot=refund_percent_snapshot,
        )

        return teetime_booking_summary_dto

