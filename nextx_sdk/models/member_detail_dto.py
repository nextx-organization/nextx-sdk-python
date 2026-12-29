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
  from ..models.subscription_summary_dto import SubscriptionSummaryDto





T = TypeVar("T", bound="MemberDetailDto")



@_attrs_define
class MemberDetailDto:
    

    id: UUID
    """ Id bản ghi """
    branch_id: UUID
    """ Id chi nhánh """
    contact_id: UUID
    """ Id khách hàng trong CRM """
    member_code: None | str
    """ Mã hội viên """
    full_name: None | str
    """ Họ và tên """
    phone: None | str
    """ Số điện thoại """
    joined_date: datetime.date
    """ Ngày gia nhập """
    is_active: bool
    """ Đang dùng """
    subscriptions: list[SubscriptionSummaryDto] | None
    """ Các gói đã đăng ký """
    created_at: datetime.datetime
    """ Thời điểm tạo """
    updated_at: datetime.datetime
    """ Thời điểm cập nhật gần nhất """
    referral_rewarded: bool
    """ Đã thưởng giới thiệu """
    email: None | str | Unset = UNSET
    """ Địa chỉ email """
    date_of_birth: datetime.date | None | Unset = UNSET
    """ Ngày sinh """
    gender: None | str | Unset = UNSET
    """ Giới tính """
    avatar_url: None | str | Unset = UNSET
    """ Đường dẫn ảnh đại diện """
    notes: None | str | Unset = UNSET
    """ Ghi chú """
    identity_number: None | str | Unset = UNSET
    """ Số căn cước hoặc hộ chiếu """
    identity_issued_date: datetime.date | None | Unset = UNSET
    """ Ngày cấp giấy tờ """
    identity_issued_place: None | str | Unset = UNSET
    """ Nơi cấp giấy tờ """
    ward: None | str | Unset = UNSET
    """ Phường, xã """
    address: None | str | Unset = UNSET
    """ Địa chỉ """
    city: None | str | Unset = UNSET
    """ Tỉnh hoặc thành phố """
    country: None | str | Unset = UNSET
    """ Quốc gia """
    phone2: None | str | Unset = UNSET
    """ Số điện thoại thứ hai """
    phone3: None | str | Unset = UNSET
    """ Số điện thoại thứ ba """
    assigned_staff_id: None | Unset | UUID = UNSET
    """ Id nhân viên phụ trách hội viên """
    assigned_staff_name: None | str | Unset = UNSET
    """ Tên nhân viên phụ trách """
    assigned_staff_code: None | str | Unset = UNSET
    """ Mã nhân viên phụ trách """
    industry_id: None | Unset | UUID = UNSET
    """ Id ngành nghề """
    industry_name: None | str | Unset = UNSET
    """ Tên ngành nghề """
    customer_group_id: None | Unset | UUID = UNSET
    """ Id nhóm khách """
    customer_group_name: None | str | Unset = UNSET
    """ Tên nhóm khách """
    source_id: None | Unset | UUID = UNSET
    """ Id nguồn """
    source_name: None | str | Unset = UNSET
    """ Tên nguồn """
    referred_by_member_id: None | Unset | UUID = UNSET
    """ Id hội viên giới thiệu """
    referred_by_member_name: None | str | Unset = UNSET
    """ Tên hội viên giới thiệu """
    referred_by_member_code: None | str | Unset = UNSET
    """ Mã hội viên giới thiệu """
    card_code: None | str | Unset = UNSET
    """ Mã thẻ hội viên """
    branch_name: None | str | Unset = UNSET
    """ Tên chi nhánh """
    contact_person_name: None | str | Unset = UNSET
    """ Tên người liên hệ """
    contact_person_phone: None | str | Unset = UNSET
    """ Số điện thoại người liên hệ """
    contact_person_relationship: None | str | Unset = UNSET
    """ Quan hệ của người liên hệ với khách """
    device_employee_no: None | str | Unset = UNSET
    """ Mã người dùng trên máy chấm công """
    tax_code: None | str | Unset = UNSET
    """ Mã số thuế """
    device_pin: None | str | Unset = UNSET
    """ Mã PIN trên thiết bị """
    app_account_warning: None | str | Unset = UNSET
    """ Cảnh báo về tài khoản ứng dụng """
    contact_sync_warning: None | str | Unset = UNSET
    """ Cảnh báo khi đồng bộ sang CRM """
    tag_ids: list[UUID] | None | Unset = UNSET
    """ Id các nhãn """
    tag_sync_warning: None | str | Unset = UNSET
    """ Cảnh báo khi đồng bộ nhãn """
    loyalty_points: int | None | Unset = UNSET
    """ Điểm tích luỹ """
    invoice_name: None | str | Unset = UNSET
    """ Tên trên hoá đơn """





    def to_dict(self) -> dict[str, Any]:
        from ..models.subscription_summary_dto import SubscriptionSummaryDto # noqa: PLC0415
        id = str(self.id)

        branch_id = str(self.branch_id)

        contact_id = str(self.contact_id)

        member_code: None | str
        member_code = self.member_code

        full_name: None | str
        full_name = self.full_name

        phone: None | str
        phone = self.phone

        joined_date = self.joined_date.isoformat()

        is_active = self.is_active

        subscriptions: list[dict[str, Any]] | None
        if isinstance(self.subscriptions, list):
            subscriptions = []
            for subscriptions_type_0_item_data in self.subscriptions:
                subscriptions_type_0_item = subscriptions_type_0_item_data.to_dict()
                subscriptions.append(subscriptions_type_0_item)


        else:
            subscriptions = self.subscriptions

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        referral_rewarded = self.referral_rewarded

        email: None | str | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        else:
            email = self.email

        date_of_birth: None | str | Unset
        if isinstance(self.date_of_birth, Unset):
            date_of_birth = UNSET
        elif isinstance(self.date_of_birth, datetime.date):
            date_of_birth = self.date_of_birth.isoformat()
        else:
            date_of_birth = self.date_of_birth

        gender: None | str | Unset
        if isinstance(self.gender, Unset):
            gender = UNSET
        else:
            gender = self.gender

        avatar_url: None | str | Unset
        if isinstance(self.avatar_url, Unset):
            avatar_url = UNSET
        else:
            avatar_url = self.avatar_url

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        identity_number: None | str | Unset
        if isinstance(self.identity_number, Unset):
            identity_number = UNSET
        else:
            identity_number = self.identity_number

        identity_issued_date: None | str | Unset
        if isinstance(self.identity_issued_date, Unset):
            identity_issued_date = UNSET
        elif isinstance(self.identity_issued_date, datetime.date):
            identity_issued_date = self.identity_issued_date.isoformat()
        else:
            identity_issued_date = self.identity_issued_date

        identity_issued_place: None | str | Unset
        if isinstance(self.identity_issued_place, Unset):
            identity_issued_place = UNSET
        else:
            identity_issued_place = self.identity_issued_place

        ward: None | str | Unset
        if isinstance(self.ward, Unset):
            ward = UNSET
        else:
            ward = self.ward

        address: None | str | Unset
        if isinstance(self.address, Unset):
            address = UNSET
        else:
            address = self.address

        city: None | str | Unset
        if isinstance(self.city, Unset):
            city = UNSET
        else:
            city = self.city

        country: None | str | Unset
        if isinstance(self.country, Unset):
            country = UNSET
        else:
            country = self.country

        phone2: None | str | Unset
        if isinstance(self.phone2, Unset):
            phone2 = UNSET
        else:
            phone2 = self.phone2

        phone3: None | str | Unset
        if isinstance(self.phone3, Unset):
            phone3 = UNSET
        else:
            phone3 = self.phone3

        assigned_staff_id: None | str | Unset
        if isinstance(self.assigned_staff_id, Unset):
            assigned_staff_id = UNSET
        elif isinstance(self.assigned_staff_id, UUID):
            assigned_staff_id = str(self.assigned_staff_id)
        else:
            assigned_staff_id = self.assigned_staff_id

        assigned_staff_name: None | str | Unset
        if isinstance(self.assigned_staff_name, Unset):
            assigned_staff_name = UNSET
        else:
            assigned_staff_name = self.assigned_staff_name

        assigned_staff_code: None | str | Unset
        if isinstance(self.assigned_staff_code, Unset):
            assigned_staff_code = UNSET
        else:
            assigned_staff_code = self.assigned_staff_code

        industry_id: None | str | Unset
        if isinstance(self.industry_id, Unset):
            industry_id = UNSET
        elif isinstance(self.industry_id, UUID):
            industry_id = str(self.industry_id)
        else:
            industry_id = self.industry_id

        industry_name: None | str | Unset
        if isinstance(self.industry_name, Unset):
            industry_name = UNSET
        else:
            industry_name = self.industry_name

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

        source_id: None | str | Unset
        if isinstance(self.source_id, Unset):
            source_id = UNSET
        elif isinstance(self.source_id, UUID):
            source_id = str(self.source_id)
        else:
            source_id = self.source_id

        source_name: None | str | Unset
        if isinstance(self.source_name, Unset):
            source_name = UNSET
        else:
            source_name = self.source_name

        referred_by_member_id: None | str | Unset
        if isinstance(self.referred_by_member_id, Unset):
            referred_by_member_id = UNSET
        elif isinstance(self.referred_by_member_id, UUID):
            referred_by_member_id = str(self.referred_by_member_id)
        else:
            referred_by_member_id = self.referred_by_member_id

        referred_by_member_name: None | str | Unset
        if isinstance(self.referred_by_member_name, Unset):
            referred_by_member_name = UNSET
        else:
            referred_by_member_name = self.referred_by_member_name

        referred_by_member_code: None | str | Unset
        if isinstance(self.referred_by_member_code, Unset):
            referred_by_member_code = UNSET
        else:
            referred_by_member_code = self.referred_by_member_code

        card_code: None | str | Unset
        if isinstance(self.card_code, Unset):
            card_code = UNSET
        else:
            card_code = self.card_code

        branch_name: None | str | Unset
        if isinstance(self.branch_name, Unset):
            branch_name = UNSET
        else:
            branch_name = self.branch_name

        contact_person_name: None | str | Unset
        if isinstance(self.contact_person_name, Unset):
            contact_person_name = UNSET
        else:
            contact_person_name = self.contact_person_name

        contact_person_phone: None | str | Unset
        if isinstance(self.contact_person_phone, Unset):
            contact_person_phone = UNSET
        else:
            contact_person_phone = self.contact_person_phone

        contact_person_relationship: None | str | Unset
        if isinstance(self.contact_person_relationship, Unset):
            contact_person_relationship = UNSET
        else:
            contact_person_relationship = self.contact_person_relationship

        device_employee_no: None | str | Unset
        if isinstance(self.device_employee_no, Unset):
            device_employee_no = UNSET
        else:
            device_employee_no = self.device_employee_no

        tax_code: None | str | Unset
        if isinstance(self.tax_code, Unset):
            tax_code = UNSET
        else:
            tax_code = self.tax_code

        device_pin: None | str | Unset
        if isinstance(self.device_pin, Unset):
            device_pin = UNSET
        else:
            device_pin = self.device_pin

        app_account_warning: None | str | Unset
        if isinstance(self.app_account_warning, Unset):
            app_account_warning = UNSET
        else:
            app_account_warning = self.app_account_warning

        contact_sync_warning: None | str | Unset
        if isinstance(self.contact_sync_warning, Unset):
            contact_sync_warning = UNSET
        else:
            contact_sync_warning = self.contact_sync_warning

        tag_ids: list[str] | None | Unset
        if isinstance(self.tag_ids, Unset):
            tag_ids = UNSET
        elif isinstance(self.tag_ids, list):
            tag_ids = []
            for tag_ids_type_0_item_data in self.tag_ids:
                tag_ids_type_0_item = str(tag_ids_type_0_item_data)
                tag_ids.append(tag_ids_type_0_item)


        else:
            tag_ids = self.tag_ids

        tag_sync_warning: None | str | Unset
        if isinstance(self.tag_sync_warning, Unset):
            tag_sync_warning = UNSET
        else:
            tag_sync_warning = self.tag_sync_warning

        loyalty_points: int | None | Unset
        if isinstance(self.loyalty_points, Unset):
            loyalty_points = UNSET
        else:
            loyalty_points = self.loyalty_points

        invoice_name: None | str | Unset
        if isinstance(self.invoice_name, Unset):
            invoice_name = UNSET
        else:
            invoice_name = self.invoice_name


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "branchId": branch_id,
            "contactId": contact_id,
            "memberCode": member_code,
            "fullName": full_name,
            "phone": phone,
            "joinedDate": joined_date,
            "isActive": is_active,
            "subscriptions": subscriptions,
            "createdAt": created_at,
            "updatedAt": updated_at,
            "referralRewarded": referral_rewarded,
        })
        if email is not UNSET:
            field_dict["email"] = email
        if date_of_birth is not UNSET:
            field_dict["dateOfBirth"] = date_of_birth
        if gender is not UNSET:
            field_dict["gender"] = gender
        if avatar_url is not UNSET:
            field_dict["avatarUrl"] = avatar_url
        if notes is not UNSET:
            field_dict["notes"] = notes
        if identity_number is not UNSET:
            field_dict["identityNumber"] = identity_number
        if identity_issued_date is not UNSET:
            field_dict["identityIssuedDate"] = identity_issued_date
        if identity_issued_place is not UNSET:
            field_dict["identityIssuedPlace"] = identity_issued_place
        if ward is not UNSET:
            field_dict["ward"] = ward
        if address is not UNSET:
            field_dict["address"] = address
        if city is not UNSET:
            field_dict["city"] = city
        if country is not UNSET:
            field_dict["country"] = country
        if phone2 is not UNSET:
            field_dict["phone2"] = phone2
        if phone3 is not UNSET:
            field_dict["phone3"] = phone3
        if assigned_staff_id is not UNSET:
            field_dict["assignedStaffId"] = assigned_staff_id
        if assigned_staff_name is not UNSET:
            field_dict["assignedStaffName"] = assigned_staff_name
        if assigned_staff_code is not UNSET:
            field_dict["assignedStaffCode"] = assigned_staff_code
        if industry_id is not UNSET:
            field_dict["industryId"] = industry_id
        if industry_name is not UNSET:
            field_dict["industryName"] = industry_name
        if customer_group_id is not UNSET:
            field_dict["customerGroupId"] = customer_group_id
        if customer_group_name is not UNSET:
            field_dict["customerGroupName"] = customer_group_name
        if source_id is not UNSET:
            field_dict["sourceId"] = source_id
        if source_name is not UNSET:
            field_dict["sourceName"] = source_name
        if referred_by_member_id is not UNSET:
            field_dict["referredByMemberId"] = referred_by_member_id
        if referred_by_member_name is not UNSET:
            field_dict["referredByMemberName"] = referred_by_member_name
        if referred_by_member_code is not UNSET:
            field_dict["referredByMemberCode"] = referred_by_member_code
        if card_code is not UNSET:
            field_dict["cardCode"] = card_code
        if branch_name is not UNSET:
            field_dict["branchName"] = branch_name
        if contact_person_name is not UNSET:
            field_dict["contactPersonName"] = contact_person_name
        if contact_person_phone is not UNSET:
            field_dict["contactPersonPhone"] = contact_person_phone
        if contact_person_relationship is not UNSET:
            field_dict["contactPersonRelationship"] = contact_person_relationship
        if device_employee_no is not UNSET:
            field_dict["deviceEmployeeNo"] = device_employee_no
        if tax_code is not UNSET:
            field_dict["taxCode"] = tax_code
        if device_pin is not UNSET:
            field_dict["devicePin"] = device_pin
        if app_account_warning is not UNSET:
            field_dict["appAccountWarning"] = app_account_warning
        if contact_sync_warning is not UNSET:
            field_dict["contactSyncWarning"] = contact_sync_warning
        if tag_ids is not UNSET:
            field_dict["tagIds"] = tag_ids
        if tag_sync_warning is not UNSET:
            field_dict["tagSyncWarning"] = tag_sync_warning
        if loyalty_points is not UNSET:
            field_dict["loyaltyPoints"] = loyalty_points
        if invoice_name is not UNSET:
            field_dict["invoiceName"] = invoice_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.subscription_summary_dto import SubscriptionSummaryDto # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        branch_id = UUID(d.pop("branchId"))




        contact_id = UUID(d.pop("contactId"))




        def _parse_member_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        member_code = _parse_member_code(d.pop("memberCode"))


        def _parse_full_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        full_name = _parse_full_name(d.pop("fullName"))


        def _parse_phone(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        phone = _parse_phone(d.pop("phone"))


        joined_date = datetime.date.fromisoformat(d.pop("joinedDate"))




        is_active = d.pop("isActive")

        def _parse_subscriptions(data: object) -> list[SubscriptionSummaryDto] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                subscriptions_type_0 = []
                _subscriptions_type_0 = data
                for subscriptions_type_0_item_data in (_subscriptions_type_0):
                    subscriptions_type_0_item = SubscriptionSummaryDto.from_dict(subscriptions_type_0_item_data)



                    subscriptions_type_0.append(subscriptions_type_0_item)

                return subscriptions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SubscriptionSummaryDto] | None, data)

        subscriptions = _parse_subscriptions(d.pop("subscriptions"))


        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))




        updated_at = datetime.datetime.fromisoformat(d.pop("updatedAt"))




        referral_rewarded = d.pop("referralRewarded")

        def _parse_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email = _parse_email(d.pop("email", UNSET))


        def _parse_date_of_birth(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_of_birth_type_0 = datetime.date.fromisoformat(data)



                return date_of_birth_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        date_of_birth = _parse_date_of_birth(d.pop("dateOfBirth", UNSET))


        def _parse_gender(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gender = _parse_gender(d.pop("gender", UNSET))


        def _parse_avatar_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        avatar_url = _parse_avatar_url(d.pop("avatarUrl", UNSET))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        def _parse_identity_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        identity_number = _parse_identity_number(d.pop("identityNumber", UNSET))


        def _parse_identity_issued_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                identity_issued_date_type_0 = datetime.date.fromisoformat(data)



                return identity_issued_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        identity_issued_date = _parse_identity_issued_date(d.pop("identityIssuedDate", UNSET))


        def _parse_identity_issued_place(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        identity_issued_place = _parse_identity_issued_place(d.pop("identityIssuedPlace", UNSET))


        def _parse_ward(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ward = _parse_ward(d.pop("ward", UNSET))


        def _parse_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address = _parse_address(d.pop("address", UNSET))


        def _parse_city(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        city = _parse_city(d.pop("city", UNSET))


        def _parse_country(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        country = _parse_country(d.pop("country", UNSET))


        def _parse_phone2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone2 = _parse_phone2(d.pop("phone2", UNSET))


        def _parse_phone3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone3 = _parse_phone3(d.pop("phone3", UNSET))


        def _parse_assigned_staff_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                assigned_staff_id_type_0 = UUID(data)



                return assigned_staff_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        assigned_staff_id = _parse_assigned_staff_id(d.pop("assignedStaffId", UNSET))


        def _parse_assigned_staff_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        assigned_staff_name = _parse_assigned_staff_name(d.pop("assignedStaffName", UNSET))


        def _parse_assigned_staff_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        assigned_staff_code = _parse_assigned_staff_code(d.pop("assignedStaffCode", UNSET))


        def _parse_industry_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                industry_id_type_0 = UUID(data)



                return industry_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        industry_id = _parse_industry_id(d.pop("industryId", UNSET))


        def _parse_industry_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        industry_name = _parse_industry_name(d.pop("industryName", UNSET))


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


        def _parse_source_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                source_id_type_0 = UUID(data)



                return source_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        source_id = _parse_source_id(d.pop("sourceId", UNSET))


        def _parse_source_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source_name = _parse_source_name(d.pop("sourceName", UNSET))


        def _parse_referred_by_member_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                referred_by_member_id_type_0 = UUID(data)



                return referred_by_member_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        referred_by_member_id = _parse_referred_by_member_id(d.pop("referredByMemberId", UNSET))


        def _parse_referred_by_member_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        referred_by_member_name = _parse_referred_by_member_name(d.pop("referredByMemberName", UNSET))


        def _parse_referred_by_member_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        referred_by_member_code = _parse_referred_by_member_code(d.pop("referredByMemberCode", UNSET))


        def _parse_card_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        card_code = _parse_card_code(d.pop("cardCode", UNSET))


        def _parse_branch_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        branch_name = _parse_branch_name(d.pop("branchName", UNSET))


        def _parse_contact_person_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_person_name = _parse_contact_person_name(d.pop("contactPersonName", UNSET))


        def _parse_contact_person_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_person_phone = _parse_contact_person_phone(d.pop("contactPersonPhone", UNSET))


        def _parse_contact_person_relationship(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_person_relationship = _parse_contact_person_relationship(d.pop("contactPersonRelationship", UNSET))


        def _parse_device_employee_no(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        device_employee_no = _parse_device_employee_no(d.pop("deviceEmployeeNo", UNSET))


        def _parse_tax_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tax_code = _parse_tax_code(d.pop("taxCode", UNSET))


        def _parse_device_pin(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        device_pin = _parse_device_pin(d.pop("devicePin", UNSET))


        def _parse_app_account_warning(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        app_account_warning = _parse_app_account_warning(d.pop("appAccountWarning", UNSET))


        def _parse_contact_sync_warning(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_sync_warning = _parse_contact_sync_warning(d.pop("contactSyncWarning", UNSET))


        def _parse_tag_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tag_ids_type_0 = []
                _tag_ids_type_0 = data
                for tag_ids_type_0_item_data in (_tag_ids_type_0):
                    tag_ids_type_0_item = UUID(tag_ids_type_0_item_data)



                    tag_ids_type_0.append(tag_ids_type_0_item)

                return tag_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        tag_ids = _parse_tag_ids(d.pop("tagIds", UNSET))


        def _parse_tag_sync_warning(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tag_sync_warning = _parse_tag_sync_warning(d.pop("tagSyncWarning", UNSET))


        def _parse_loyalty_points(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        loyalty_points = _parse_loyalty_points(d.pop("loyaltyPoints", UNSET))


        def _parse_invoice_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_name = _parse_invoice_name(d.pop("invoiceName", UNSET))


        member_detail_dto = cls(
            id=id,
            branch_id=branch_id,
            contact_id=contact_id,
            member_code=member_code,
            full_name=full_name,
            phone=phone,
            joined_date=joined_date,
            is_active=is_active,
            subscriptions=subscriptions,
            created_at=created_at,
            updated_at=updated_at,
            referral_rewarded=referral_rewarded,
            email=email,
            date_of_birth=date_of_birth,
            gender=gender,
            avatar_url=avatar_url,
            notes=notes,
            identity_number=identity_number,
            identity_issued_date=identity_issued_date,
            identity_issued_place=identity_issued_place,
            ward=ward,
            address=address,
            city=city,
            country=country,
            phone2=phone2,
            phone3=phone3,
            assigned_staff_id=assigned_staff_id,
            assigned_staff_name=assigned_staff_name,
            assigned_staff_code=assigned_staff_code,
            industry_id=industry_id,
            industry_name=industry_name,
            customer_group_id=customer_group_id,
            customer_group_name=customer_group_name,
            source_id=source_id,
            source_name=source_name,
            referred_by_member_id=referred_by_member_id,
            referred_by_member_name=referred_by_member_name,
            referred_by_member_code=referred_by_member_code,
            card_code=card_code,
            branch_name=branch_name,
            contact_person_name=contact_person_name,
            contact_person_phone=contact_person_phone,
            contact_person_relationship=contact_person_relationship,
            device_employee_no=device_employee_no,
            tax_code=tax_code,
            device_pin=device_pin,
            app_account_warning=app_account_warning,
            contact_sync_warning=contact_sync_warning,
            tag_ids=tag_ids,
            tag_sync_warning=tag_sync_warning,
            loyalty_points=loyalty_points,
            invoice_name=invoice_name,
        )

        return member_detail_dto

