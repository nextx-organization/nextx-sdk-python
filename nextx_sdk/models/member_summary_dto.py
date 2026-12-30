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






T = TypeVar("T", bound="MemberSummaryDto")



@_attrs_define
class MemberSummaryDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    membership_code: None | str | Unset = UNSET
    """ Mã thẻ hội viên """
    full_name: None | str | Unset = UNSET
    """ Họ và tên """
    gender: None | str | Unset = UNSET
    """ Giới tính """
    date_of_birth: datetime.date | None | Unset = UNSET
    """ Ngày sinh """
    phone: None | str | Unset = UNSET
    """ Số điện thoại """
    email: None | str | Unset = UNSET
    """ Địa chỉ email """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    member_group_id: None | Unset | UUID = UNSET
    """ Id nhóm hội viên """
    member_group_name: None | str | Unset = UNSET
    """ Tên nhóm hội viên """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    avatar_url: None | str | Unset = UNSET
    """ Đường dẫn ảnh đại diện """
    total_debt: int | Unset = UNSET
    """ Tổng nợ, VND """
    advance_remaining: int | Unset = UNSET
    """ Tiền trả trước còn lại, VND """
    invoice_name: None | str | Unset = UNSET
    """ Tên trên hoá đơn """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        membership_code: None | str | Unset
        if isinstance(self.membership_code, Unset):
            membership_code = UNSET
        else:
            membership_code = self.membership_code

        full_name: None | str | Unset
        if isinstance(self.full_name, Unset):
            full_name = UNSET
        else:
            full_name = self.full_name

        gender: None | str | Unset
        if isinstance(self.gender, Unset):
            gender = UNSET
        else:
            gender = self.gender

        date_of_birth: None | str | Unset
        if isinstance(self.date_of_birth, Unset):
            date_of_birth = UNSET
        elif isinstance(self.date_of_birth, datetime.date):
            date_of_birth = self.date_of_birth.isoformat()
        else:
            date_of_birth = self.date_of_birth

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

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        member_group_id: None | str | Unset
        if isinstance(self.member_group_id, Unset):
            member_group_id = UNSET
        elif isinstance(self.member_group_id, UUID):
            member_group_id = str(self.member_group_id)
        else:
            member_group_id = self.member_group_id

        member_group_name: None | str | Unset
        if isinstance(self.member_group_name, Unset):
            member_group_name = UNSET
        else:
            member_group_name = self.member_group_name

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        avatar_url: None | str | Unset
        if isinstance(self.avatar_url, Unset):
            avatar_url = UNSET
        else:
            avatar_url = self.avatar_url

        total_debt = self.total_debt

        advance_remaining = self.advance_remaining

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
        if membership_code is not UNSET:
            field_dict["membershipCode"] = membership_code
        if full_name is not UNSET:
            field_dict["fullName"] = full_name
        if gender is not UNSET:
            field_dict["gender"] = gender
        if date_of_birth is not UNSET:
            field_dict["dateOfBirth"] = date_of_birth
        if phone is not UNSET:
            field_dict["phone"] = phone
        if email is not UNSET:
            field_dict["email"] = email
        if status is not UNSET:
            field_dict["status"] = status
        if member_group_id is not UNSET:
            field_dict["memberGroupId"] = member_group_id
        if member_group_name is not UNSET:
            field_dict["memberGroupName"] = member_group_name
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if avatar_url is not UNSET:
            field_dict["avatarUrl"] = avatar_url
        if total_debt is not UNSET:
            field_dict["totalDebt"] = total_debt
        if advance_remaining is not UNSET:
            field_dict["advanceRemaining"] = advance_remaining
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




        def _parse_membership_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        membership_code = _parse_membership_code(d.pop("membershipCode", UNSET))


        def _parse_full_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        full_name = _parse_full_name(d.pop("fullName", UNSET))


        def _parse_gender(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gender = _parse_gender(d.pop("gender", UNSET))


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


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_member_group_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                member_group_id_type_0 = UUID(data)



                return member_group_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        member_group_id = _parse_member_group_id(d.pop("memberGroupId", UNSET))


        def _parse_member_group_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        member_group_name = _parse_member_group_name(d.pop("memberGroupName", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        def _parse_avatar_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        avatar_url = _parse_avatar_url(d.pop("avatarUrl", UNSET))


        total_debt = d.pop("totalDebt", UNSET)

        advance_remaining = d.pop("advanceRemaining", UNSET)

        def _parse_invoice_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_name = _parse_invoice_name(d.pop("invoiceName", UNSET))


        member_summary_dto = cls(
            id=id,
            membership_code=membership_code,
            full_name=full_name,
            gender=gender,
            date_of_birth=date_of_birth,
            phone=phone,
            email=email,
            status=status,
            member_group_id=member_group_id,
            member_group_name=member_group_name,
            created_at=created_at,
            avatar_url=avatar_url,
            total_debt=total_debt,
            advance_remaining=advance_remaining,
            invoice_name=invoice_name,
        )

        return member_summary_dto

