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






T = TypeVar("T", bound="SportProfileSummaryDto")



@_attrs_define
class SportProfileSummaryDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    gym_profile_id: UUID | Unset = UNSET
    """ Id người chơi, giống `id` """
    contact_id: UUID | Unset = UNSET
    """ Id khách hàng trong CRM """
    full_name: None | str | Unset = UNSET
    """ Họ và tên """
    phone: None | str | Unset = UNSET
    """ Số điện thoại """
    email: None | str | Unset = UNSET
    """ Địa chỉ email """
    member_code: None | str | Unset = UNSET
    """ Mã người chơi """
    preferred_sport_type_id: None | Unset | UUID = UNSET
    """ Id môn thường chơi """
    preferred_sport_type_name: None | str | Unset = UNSET
    """ Tên môn thường chơi """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    no_show_count: int | Unset = UNSET
    """ Số lần đặt mà không đến """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    last_booking_at: datetime.datetime | None | Unset = UNSET
    """ Lần đặt sân gần nhất """
    total_bookings: int | Unset = UNSET
    """ Số đơn đặt sân, không tính đơn huỷ """
    tier_id: None | Unset | UUID = UNSET
    """ Id hạng thành viên """
    tier_name: None | str | Unset = UNSET
    """ Tên hạng thành viên """
    tier_discount_percent: float | Unset = UNSET
    """ Mức giảm theo hạng, %; `0` khi hạng giảm theo số tiền """
    tier_discount_value: float | Unset = UNSET
    """ Mức giảm theo hạng, hiểu theo `tierDiscountType` """
    tier_discount_type: None | str | Unset = UNSET
    """ Kiểu giảm theo hạng: `Percent` theo %, `Fixed` theo số tiền """
    spend_last_12_months: float | Unset = UNSET
    """ Chi tiêu 12 tháng tính tới lần xếp hạng gần nhất, VND """
    point_balance: int | Unset = UNSET
    """ Số điểm hiện có """
    customer_group_id: None | Unset | UUID = UNSET
    """ Id nhóm khách """
    customer_group_name: None | str | Unset = UNSET
    """ Tên nhóm khách """
    avatar_url: None | str | Unset = UNSET
    """ Đường dẫn ảnh đại diện """
    invoice_name: None | str | Unset = UNSET
    """ Tên trên hoá đơn """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        gym_profile_id: str | Unset = UNSET
        if not isinstance(self.gym_profile_id, Unset):
            gym_profile_id = str(self.gym_profile_id)

        contact_id: str | Unset = UNSET
        if not isinstance(self.contact_id, Unset):
            contact_id = str(self.contact_id)

        full_name: None | str | Unset
        if isinstance(self.full_name, Unset):
            full_name = UNSET
        else:
            full_name = self.full_name

        phone: None | str | Unset
        if isinstance(self.phone, Unset):
            phone = UNSET
        else:
            phone = self.phone

        email: None | str | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        else:
            email = self.email

        member_code: None | str | Unset
        if isinstance(self.member_code, Unset):
            member_code = UNSET
        else:
            member_code = self.member_code

        preferred_sport_type_id: None | str | Unset
        if isinstance(self.preferred_sport_type_id, Unset):
            preferred_sport_type_id = UNSET
        elif isinstance(self.preferred_sport_type_id, UUID):
            preferred_sport_type_id = str(self.preferred_sport_type_id)
        else:
            preferred_sport_type_id = self.preferred_sport_type_id

        preferred_sport_type_name: None | str | Unset
        if isinstance(self.preferred_sport_type_name, Unset):
            preferred_sport_type_name = UNSET
        else:
            preferred_sport_type_name = self.preferred_sport_type_name

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        no_show_count = self.no_show_count

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        last_booking_at: None | str | Unset
        if isinstance(self.last_booking_at, Unset):
            last_booking_at = UNSET
        elif isinstance(self.last_booking_at, datetime.datetime):
            last_booking_at = self.last_booking_at.isoformat()
        else:
            last_booking_at = self.last_booking_at

        total_bookings = self.total_bookings

        tier_id: None | str | Unset
        if isinstance(self.tier_id, Unset):
            tier_id = UNSET
        elif isinstance(self.tier_id, UUID):
            tier_id = str(self.tier_id)
        else:
            tier_id = self.tier_id

        tier_name: None | str | Unset
        if isinstance(self.tier_name, Unset):
            tier_name = UNSET
        else:
            tier_name = self.tier_name

        tier_discount_percent = self.tier_discount_percent

        tier_discount_value = self.tier_discount_value

        tier_discount_type: None | str | Unset
        if isinstance(self.tier_discount_type, Unset):
            tier_discount_type = UNSET
        else:
            tier_discount_type = self.tier_discount_type

        spend_last_12_months = self.spend_last_12_months

        point_balance = self.point_balance

        customer_group_id: None | str | Unset
        if isinstance(self.customer_group_id, Unset):
            customer_group_id = UNSET
        elif isinstance(self.customer_group_id, UUID):
            customer_group_id = str(self.customer_group_id)
        else:
            customer_group_id = self.customer_group_id

        customer_group_name: None | str | Unset
        if isinstance(self.customer_group_name, Unset):
            customer_group_name = UNSET
        else:
            customer_group_name = self.customer_group_name

        avatar_url: None | str | Unset
        if isinstance(self.avatar_url, Unset):
            avatar_url = UNSET
        else:
            avatar_url = self.avatar_url

        invoice_name: None | str | Unset
        if isinstance(self.invoice_name, Unset):
            invoice_name = UNSET
        else:
            invoice_name = self.invoice_name


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if gym_profile_id is not UNSET:
            field_dict["gymProfileId"] = gym_profile_id
        if contact_id is not UNSET:
            field_dict["contactId"] = contact_id
        if full_name is not UNSET:
            field_dict["fullName"] = full_name
        if phone is not UNSET:
            field_dict["phone"] = phone
        if email is not UNSET:
            field_dict["email"] = email
        if member_code is not UNSET:
            field_dict["memberCode"] = member_code
        if preferred_sport_type_id is not UNSET:
            field_dict["preferredSportTypeId"] = preferred_sport_type_id
        if preferred_sport_type_name is not UNSET:
            field_dict["preferredSportTypeName"] = preferred_sport_type_name
        if status is not UNSET:
            field_dict["status"] = status
        if no_show_count is not UNSET:
            field_dict["noShowCount"] = no_show_count
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if last_booking_at is not UNSET:
            field_dict["lastBookingAt"] = last_booking_at
        if total_bookings is not UNSET:
            field_dict["totalBookings"] = total_bookings
        if tier_id is not UNSET:
            field_dict["tierId"] = tier_id
        if tier_name is not UNSET:
            field_dict["tierName"] = tier_name
        if tier_discount_percent is not UNSET:
            field_dict["tierDiscountPercent"] = tier_discount_percent
        if tier_discount_value is not UNSET:
            field_dict["tierDiscountValue"] = tier_discount_value
        if tier_discount_type is not UNSET:
            field_dict["tierDiscountType"] = tier_discount_type
        if spend_last_12_months is not UNSET:
            field_dict["spendLast12Months"] = spend_last_12_months
        if point_balance is not UNSET:
            field_dict["pointBalance"] = point_balance
        if customer_group_id is not UNSET:
            field_dict["customerGroupId"] = customer_group_id
        if customer_group_name is not UNSET:
            field_dict["customerGroupName"] = customer_group_name
        if avatar_url is not UNSET:
            field_dict["avatarUrl"] = avatar_url
        if invoice_name is not UNSET:
            field_dict["invoiceName"] = invoice_name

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




        _gym_profile_id = d.pop("gymProfileId", UNSET)
        gym_profile_id: UUID | Unset
        if isinstance(_gym_profile_id,  Unset):
            gym_profile_id = UNSET
        else:
            gym_profile_id = UUID(_gym_profile_id)




        _contact_id = d.pop("contactId", UNSET)
        contact_id: UUID | Unset
        if isinstance(_contact_id,  Unset):
            contact_id = UNSET
        else:
            contact_id = UUID(_contact_id)




        def _parse_full_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        full_name = _parse_full_name(d.pop("fullName", UNSET))


        def _parse_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone = _parse_phone(d.pop("phone", UNSET))


        def _parse_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email = _parse_email(d.pop("email", UNSET))


        def _parse_member_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        member_code = _parse_member_code(d.pop("memberCode", UNSET))


        def _parse_preferred_sport_type_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                preferred_sport_type_id_type_0 = UUID(data)



                return preferred_sport_type_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        preferred_sport_type_id = _parse_preferred_sport_type_id(d.pop("preferredSportTypeId", UNSET))


        def _parse_preferred_sport_type_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        preferred_sport_type_name = _parse_preferred_sport_type_name(d.pop("preferredSportTypeName", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        no_show_count = d.pop("noShowCount", UNSET)

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        def _parse_last_booking_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_booking_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_booking_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_booking_at = _parse_last_booking_at(d.pop("lastBookingAt", UNSET))


        total_bookings = d.pop("totalBookings", UNSET)

        def _parse_tier_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                tier_id_type_0 = UUID(data)



                return tier_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        tier_id = _parse_tier_id(d.pop("tierId", UNSET))


        def _parse_tier_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tier_name = _parse_tier_name(d.pop("tierName", UNSET))


        tier_discount_percent = d.pop("tierDiscountPercent", UNSET)

        tier_discount_value = d.pop("tierDiscountValue", UNSET)

        def _parse_tier_discount_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tier_discount_type = _parse_tier_discount_type(d.pop("tierDiscountType", UNSET))


        spend_last_12_months = d.pop("spendLast12Months", UNSET)

        point_balance = d.pop("pointBalance", UNSET)

        def _parse_customer_group_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                customer_group_id_type_0 = UUID(data)



                return customer_group_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        customer_group_id = _parse_customer_group_id(d.pop("customerGroupId", UNSET))


        def _parse_customer_group_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        customer_group_name = _parse_customer_group_name(d.pop("customerGroupName", UNSET))


        def _parse_avatar_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        avatar_url = _parse_avatar_url(d.pop("avatarUrl", UNSET))


        def _parse_invoice_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_name = _parse_invoice_name(d.pop("invoiceName", UNSET))


        sport_profile_summary_dto = cls(
            id=id,
            gym_profile_id=gym_profile_id,
            contact_id=contact_id,
            full_name=full_name,
            phone=phone,
            email=email,
            member_code=member_code,
            preferred_sport_type_id=preferred_sport_type_id,
            preferred_sport_type_name=preferred_sport_type_name,
            status=status,
            no_show_count=no_show_count,
            created_at=created_at,
            last_booking_at=last_booking_at,
            total_bookings=total_bookings,
            tier_id=tier_id,
            tier_name=tier_name,
            tier_discount_percent=tier_discount_percent,
            tier_discount_value=tier_discount_value,
            tier_discount_type=tier_discount_type,
            spend_last_12_months=spend_last_12_months,
            point_balance=point_balance,
            customer_group_id=customer_group_id,
            customer_group_name=customer_group_name,
            avatar_url=avatar_url,
            invoice_name=invoice_name,
        )

        return sport_profile_summary_dto

