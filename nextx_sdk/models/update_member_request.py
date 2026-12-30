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






T = TypeVar("T", bound="UpdateMemberRequest")



@_attrs_define
class UpdateMemberRequest:
    

    notes: None | str | Unset = UNSET
    """ Ghi chú """
    avatar_key: None | str | Unset = UNSET
    """ Khoá tệp ảnh đại diện đã tải lên """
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
    date_of_birth: datetime.date | None | Unset = UNSET
    """ Ngày sinh """
    gender: None | str | Unset = UNSET
    """ Giới tính """
    assigned_staff_id: None | Unset | UUID = UNSET
    """ Id nhân viên phụ trách hội viên """
    assigned_staff_name: None | str | Unset = UNSET
    """ Tên nhân viên phụ trách """
    full_name: None | str | Unset = UNSET
    """ Họ và tên """
    phone: None | str | Unset = UNSET
    """ Số điện thoại """
    email: None | str | Unset = UNSET
    """ Địa chỉ email """
    industry_id: None | Unset | UUID = UNSET
    """ Id ngành nghề """
    clear_industry: bool | Unset = UNSET
    """ `true` để bỏ ngành nghề """
    customer_group_id: None | Unset | UUID = UNSET
    """ Id nhóm khách """
    clear_customer_group: bool | Unset = UNSET
    """ `true` để bỏ nhóm khách """
    source_id: None | Unset | UUID = UNSET
    """ Id nguồn """
    clear_source: bool | Unset = UNSET
    """ `true` để bỏ nguồn khách """
    referred_by_member_id: None | Unset | UUID = UNSET
    """ Id hội viên giới thiệu """
    clear_referrer: bool | Unset = UNSET
    """ `true` để bỏ người giới thiệu """
    tag_ids: list[UUID] | None | Unset = UNSET
    """ Id các nhãn """
    clear_avatar: bool | Unset = UNSET
    """ `true` để xoá ảnh đại diện """
    joined_at: datetime.date | None | Unset = UNSET
    """ Ngày gia nhập """
    card_code: None | str | Unset = UNSET
    """ Mã thẻ hội viên """
    contact_person_name: None | str | Unset = UNSET
    """ Tên người liên hệ """
    contact_person_phone: None | str | Unset = UNSET
    """ Số điện thoại người liên hệ """
    contact_person_relationship: None | str | Unset = UNSET
    """ Quan hệ của người liên hệ với khách """
    member_code: None | str | Unset = UNSET
    """ Mã hội viên """
    tax_code: None | str | Unset = UNSET
    """ Mã số thuế """
    device_employee_no: None | str | Unset = UNSET
    """ Mã người dùng trên máy chấm công """
    device_pin: None | str | Unset = UNSET
    """ Mã PIN trên thiết bị """
    referral_code: None | str | Unset = UNSET
    """ Mã giới thiệu """
    invoice_name: None | str | Unset = UNSET
    """ Tên trên hoá đơn """





    def to_dict(self) -> dict[str, Any]:
        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        avatar_key: None | str | Unset
        if isinstance(self.avatar_key, Unset):
            avatar_key = UNSET
        else:
            avatar_key = self.avatar_key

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

        industry_id: None | str | Unset
        if isinstance(self.industry_id, Unset):
            industry_id = UNSET
        elif isinstance(self.industry_id, UUID):
            industry_id = str(self.industry_id)
        else:
            industry_id = self.industry_id

        clear_industry = self.clear_industry

        customer_group_id: None | str | Unset
        if isinstance(self.customer_group_id, Unset):
            customer_group_id = UNSET
        elif isinstance(self.customer_group_id, UUID):
            customer_group_id = str(self.customer_group_id)
        else:
            customer_group_id = self.customer_group_id

        clear_customer_group = self.clear_customer_group

        source_id: None | str | Unset
        if isinstance(self.source_id, Unset):
            source_id = UNSET
        elif isinstance(self.source_id, UUID):
            source_id = str(self.source_id)
        else:
            source_id = self.source_id

        clear_source = self.clear_source

        referred_by_member_id: None | str | Unset
        if isinstance(self.referred_by_member_id, Unset):
            referred_by_member_id = UNSET
        elif isinstance(self.referred_by_member_id, UUID):
            referred_by_member_id = str(self.referred_by_member_id)
        else:
            referred_by_member_id = self.referred_by_member_id

        clear_referrer = self.clear_referrer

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

        clear_avatar = self.clear_avatar

        joined_at: None | str | Unset
        if isinstance(self.joined_at, Unset):
            joined_at = UNSET
        elif isinstance(self.joined_at, datetime.date):
            joined_at = self.joined_at.isoformat()
        else:
            joined_at = self.joined_at

        card_code: None | str | Unset
        if isinstance(self.card_code, Unset):
            card_code = UNSET
        else:
            card_code = self.card_code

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

        member_code: None | str | Unset
        if isinstance(self.member_code, Unset):
            member_code = UNSET
        else:
            member_code = self.member_code

        tax_code: None | str | Unset
        if isinstance(self.tax_code, Unset):
            tax_code = UNSET
        else:
            tax_code = self.tax_code

        device_employee_no: None | str | Unset
        if isinstance(self.device_employee_no, Unset):
            device_employee_no = UNSET
        else:
            device_employee_no = self.device_employee_no

        device_pin: None | str | Unset
        if isinstance(self.device_pin, Unset):
            device_pin = UNSET
        else:
            device_pin = self.device_pin

        referral_code: None | str | Unset
        if isinstance(self.referral_code, Unset):
            referral_code = UNSET
        else:
            referral_code = self.referral_code

        invoice_name: None | str | Unset
        if isinstance(self.invoice_name, Unset):
            invoice_name = UNSET
        else:
            invoice_name = self.invoice_name


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if notes is not UNSET:
            field_dict["notes"] = notes
        if avatar_key is not UNSET:
            field_dict["avatarKey"] = avatar_key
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
        if date_of_birth is not UNSET:
            field_dict["dateOfBirth"] = date_of_birth
        if gender is not UNSET:
            field_dict["gender"] = gender
        if assigned_staff_id is not UNSET:
            field_dict["assignedStaffId"] = assigned_staff_id
        if assigned_staff_name is not UNSET:
            field_dict["assignedStaffName"] = assigned_staff_name
        if full_name is not UNSET:
            field_dict["fullName"] = full_name
        if phone is not UNSET:
            field_dict["phone"] = phone
        if email is not UNSET:
            field_dict["email"] = email
        if industry_id is not UNSET:
            field_dict["industryId"] = industry_id
        if clear_industry is not UNSET:
            field_dict["clearIndustry"] = clear_industry
        if customer_group_id is not UNSET:
            field_dict["customerGroupId"] = customer_group_id
        if clear_customer_group is not UNSET:
            field_dict["clearCustomerGroup"] = clear_customer_group
        if source_id is not UNSET:
            field_dict["sourceId"] = source_id
        if clear_source is not UNSET:
            field_dict["clearSource"] = clear_source
        if referred_by_member_id is not UNSET:
            field_dict["referredByMemberId"] = referred_by_member_id
        if clear_referrer is not UNSET:
            field_dict["clearReferrer"] = clear_referrer
        if tag_ids is not UNSET:
            field_dict["tagIds"] = tag_ids
        if clear_avatar is not UNSET:
            field_dict["clearAvatar"] = clear_avatar
        if joined_at is not UNSET:
            field_dict["joinedAt"] = joined_at
        if card_code is not UNSET:
            field_dict["cardCode"] = card_code
        if contact_person_name is not UNSET:
            field_dict["contactPersonName"] = contact_person_name
        if contact_person_phone is not UNSET:
            field_dict["contactPersonPhone"] = contact_person_phone
        if contact_person_relationship is not UNSET:
            field_dict["contactPersonRelationship"] = contact_person_relationship
        if member_code is not UNSET:
            field_dict["memberCode"] = member_code
        if tax_code is not UNSET:
            field_dict["taxCode"] = tax_code
        if device_employee_no is not UNSET:
            field_dict["deviceEmployeeNo"] = device_employee_no
        if device_pin is not UNSET:
            field_dict["devicePin"] = device_pin
        if referral_code is not UNSET:
            field_dict["referralCode"] = referral_code
        if invoice_name is not UNSET:
            field_dict["invoiceName"] = invoice_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        def _parse_avatar_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        avatar_key = _parse_avatar_key(d.pop("avatarKey", UNSET))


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


        clear_industry = d.pop("clearIndustry", UNSET)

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


        clear_customer_group = d.pop("clearCustomerGroup", UNSET)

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


        clear_source = d.pop("clearSource", UNSET)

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


        clear_referrer = d.pop("clearReferrer", UNSET)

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


        clear_avatar = d.pop("clearAvatar", UNSET)

        def _parse_joined_at(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                joined_at_type_0 = datetime.date.fromisoformat(data)



                return joined_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        joined_at = _parse_joined_at(d.pop("joinedAt", UNSET))


        def _parse_card_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        card_code = _parse_card_code(d.pop("cardCode", UNSET))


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


        def _parse_member_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        member_code = _parse_member_code(d.pop("memberCode", UNSET))


        def _parse_tax_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tax_code = _parse_tax_code(d.pop("taxCode", UNSET))


        def _parse_device_employee_no(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        device_employee_no = _parse_device_employee_no(d.pop("deviceEmployeeNo", UNSET))


        def _parse_device_pin(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        device_pin = _parse_device_pin(d.pop("devicePin", UNSET))


        def _parse_referral_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        referral_code = _parse_referral_code(d.pop("referralCode", UNSET))


        def _parse_invoice_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_name = _parse_invoice_name(d.pop("invoiceName", UNSET))


        update_member_request = cls(
            notes=notes,
            avatar_key=avatar_key,
            identity_number=identity_number,
            identity_issued_date=identity_issued_date,
            identity_issued_place=identity_issued_place,
            ward=ward,
            address=address,
            city=city,
            country=country,
            phone2=phone2,
            phone3=phone3,
            date_of_birth=date_of_birth,
            gender=gender,
            assigned_staff_id=assigned_staff_id,
            assigned_staff_name=assigned_staff_name,
            full_name=full_name,
            phone=phone,
            email=email,
            industry_id=industry_id,
            clear_industry=clear_industry,
            customer_group_id=customer_group_id,
            clear_customer_group=clear_customer_group,
            source_id=source_id,
            clear_source=clear_source,
            referred_by_member_id=referred_by_member_id,
            clear_referrer=clear_referrer,
            tag_ids=tag_ids,
            clear_avatar=clear_avatar,
            joined_at=joined_at,
            card_code=card_code,
            contact_person_name=contact_person_name,
            contact_person_phone=contact_person_phone,
            contact_person_relationship=contact_person_relationship,
            member_code=member_code,
            tax_code=tax_code,
            device_employee_no=device_employee_no,
            device_pin=device_pin,
            referral_code=referral_code,
            invoice_name=invoice_name,
        )

        return update_member_request

