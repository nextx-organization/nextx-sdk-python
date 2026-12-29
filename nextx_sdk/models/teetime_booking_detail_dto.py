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
  from ..models.teetime_member_dto import TeetimeMemberDto
  from ..models.teetime_slot_brief_dto import TeetimeSlotBriefDto





T = TypeVar("T", bound="TeetimeBookingDetailDto")



@_attrs_define
class TeetimeBookingDetailDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    booking_code: None | str | Unset = UNSET
    """ Mã đặt chỗ """
    slot: TeetimeSlotBriefDto | Unset = UNSET
    primary_member: TeetimeMemberDto | Unset = UNSET
    guests: list[TeetimeGuestDto] | None | Unset = UNSET
    """ Khách mời """
    addons: list[TeetimeBookingAddonDto] | None | Unset = UNSET
    """ Các dịch vụ thêm """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    price_snapshot: float | Unset = UNSET
    """ Giá lúc đặt, VND """
    caddie_fee_snapshot: float | Unset = UNSET
    """ Phí caddie lúc đặt, VND """
    buggy_fee_snapshot: float | Unset = UNSET
    """ Phí xe điện lúc đặt, VND """
    total_amount: int | Unset = UNSET
    """ Tổng tiền, VND """
    addon_total: int | Unset = UNSET
    """ Tiền dịch vụ thêm, VND """
    grand_total: int | Unset = UNSET
    """ Tổng thanh toán, VND """
    receipt_id: None | Unset | UUID = UNSET
    """ Id phiếu thu """
    notes: None | str | Unset = UNSET
    """ Ghi chú """
    checkin_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm ghé """
    completed_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm hoàn tất """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """





    def to_dict(self) -> dict[str, Any]:
        from ..models.teetime_booking_addon_dto import TeetimeBookingAddonDto # noqa: PLC0415
        from ..models.teetime_guest_dto import TeetimeGuestDto # noqa: PLC0415
        from ..models.teetime_member_dto import TeetimeMemberDto # noqa: PLC0415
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

        primary_member: dict[str, Any] | Unset = UNSET
        if not isinstance(self.primary_member, Unset):
            primary_member = self.primary_member.to_dict()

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

        price_snapshot = self.price_snapshot

        caddie_fee_snapshot = self.caddie_fee_snapshot

        buggy_fee_snapshot = self.buggy_fee_snapshot

        total_amount = self.total_amount

        addon_total = self.addon_total

        grand_total = self.grand_total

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
        if primary_member is not UNSET:
            field_dict["primaryMember"] = primary_member
        if guests is not UNSET:
            field_dict["guests"] = guests
        if addons is not UNSET:
            field_dict["addons"] = addons
        if status is not UNSET:
            field_dict["status"] = status
        if price_snapshot is not UNSET:
            field_dict["priceSnapshot"] = price_snapshot
        if caddie_fee_snapshot is not UNSET:
            field_dict["caddieFeeSnapshot"] = caddie_fee_snapshot
        if buggy_fee_snapshot is not UNSET:
            field_dict["buggyFeeSnapshot"] = buggy_fee_snapshot
        if total_amount is not UNSET:
            field_dict["totalAmount"] = total_amount
        if addon_total is not UNSET:
            field_dict["addonTotal"] = addon_total
        if grand_total is not UNSET:
            field_dict["grandTotal"] = grand_total
        if receipt_id is not UNSET:
            field_dict["receiptId"] = receipt_id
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
        from ..models.teetime_member_dto import TeetimeMemberDto # noqa: PLC0415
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




        _primary_member = d.pop("primaryMember", UNSET)
        primary_member: TeetimeMemberDto | Unset
        if isinstance(_primary_member,  Unset):
            primary_member = UNSET
        else:
            primary_member = TeetimeMemberDto.from_dict(_primary_member)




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


        price_snapshot = d.pop("priceSnapshot", UNSET)

        caddie_fee_snapshot = d.pop("caddieFeeSnapshot", UNSET)

        buggy_fee_snapshot = d.pop("buggyFeeSnapshot", UNSET)

        total_amount = d.pop("totalAmount", UNSET)

        addon_total = d.pop("addonTotal", UNSET)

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




        teetime_booking_detail_dto = cls(
            id=id,
            booking_code=booking_code,
            slot=slot,
            primary_member=primary_member,
            guests=guests,
            addons=addons,
            status=status,
            price_snapshot=price_snapshot,
            caddie_fee_snapshot=caddie_fee_snapshot,
            buggy_fee_snapshot=buggy_fee_snapshot,
            total_amount=total_amount,
            addon_total=addon_total,
            grand_total=grand_total,
            receipt_id=receipt_id,
            notes=notes,
            checkin_at=checkin_at,
            completed_at=completed_at,
            created_at=created_at,
        )

        return teetime_booking_detail_dto

