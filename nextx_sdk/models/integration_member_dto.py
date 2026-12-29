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






T = TypeVar("T", bound="IntegrationMemberDto")



@_attrs_define
class IntegrationMemberDto:
    

    id: UUID
    """ Id bản ghi """
    member_code: None | str
    """ Mã hội viên """
    full_name: None | str
    """ Họ và tên """
    status: None | str
    """ Trạng thái """
    branch_id: UUID
    """ Id chi nhánh """
    joined_at: datetime.datetime
    """ Ngày gia nhập """
    created_at: datetime.datetime
    """ Thời điểm tạo """
    updated_at: datetime.datetime
    """ Thời điểm cập nhật gần nhất """
    phone: None | str | Unset = UNSET
    """ Số điện thoại """
    email: None | str | Unset = UNSET
    """ Địa chỉ email """
    gender: None | str | Unset = UNSET
    """ Giới tính """
    date_of_birth: datetime.date | None | Unset = UNSET
    """ Ngày sinh """
    branch_code: None | str | Unset = UNSET
    """ Mã chi nhánh """
    city: None | str | Unset = UNSET
    """ Tỉnh hoặc thành phố """
    district: None | str | Unset = UNSET
    """ Quận, huyện cũ """
    ward: None | str | Unset = UNSET
    """ Phường, xã """
    address: None | str | Unset = UNSET
    """ Địa chỉ """
    source: None | str | Unset = UNSET
    """ Nguồn """
    last_checkin_at: datetime.datetime | None | Unset = UNSET
    """ Lần vào hoặc ghé gần nhất """





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        member_code: None | str
        member_code = self.member_code

        full_name: None | str
        full_name = self.full_name

        status: None | str
        status = self.status

        branch_id = str(self.branch_id)

        joined_at = self.joined_at.isoformat()

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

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

        branch_code: None | str | Unset
        if isinstance(self.branch_code, Unset):
            branch_code = UNSET
        else:
            branch_code = self.branch_code

        city: None | str | Unset
        if isinstance(self.city, Unset):
            city = UNSET
        else:
            city = self.city

        district: None | str | Unset
        if isinstance(self.district, Unset):
            district = UNSET
        else:
            district = self.district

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

        source: None | str | Unset
        if isinstance(self.source, Unset):
            source = UNSET
        else:
            source = self.source

        last_checkin_at: None | str | Unset
        if isinstance(self.last_checkin_at, Unset):
            last_checkin_at = UNSET
        elif isinstance(self.last_checkin_at, datetime.datetime):
            last_checkin_at = self.last_checkin_at.isoformat()
        else:
            last_checkin_at = self.last_checkin_at


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "memberCode": member_code,
            "fullName": full_name,
            "status": status,
            "branchId": branch_id,
            "joinedAt": joined_at,
            "createdAt": created_at,
            "updatedAt": updated_at,
        })
        if phone is not UNSET:
            field_dict["phone"] = phone
        if email is not UNSET:
            field_dict["email"] = email
        if gender is not UNSET:
            field_dict["gender"] = gender
        if date_of_birth is not UNSET:
            field_dict["dateOfBirth"] = date_of_birth
        if branch_code is not UNSET:
            field_dict["branchCode"] = branch_code
        if city is not UNSET:
            field_dict["city"] = city
        if district is not UNSET:
            field_dict["district"] = district
        if ward is not UNSET:
            field_dict["ward"] = ward
        if address is not UNSET:
            field_dict["address"] = address
        if source is not UNSET:
            field_dict["source"] = source
        if last_checkin_at is not UNSET:
            field_dict["lastCheckinAt"] = last_checkin_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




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


        def _parse_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status = _parse_status(d.pop("status"))


        branch_id = UUID(d.pop("branchId"))




        joined_at = datetime.datetime.fromisoformat(d.pop("joinedAt"))




        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))




        updated_at = datetime.datetime.fromisoformat(d.pop("updatedAt"))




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


        def _parse_branch_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        branch_code = _parse_branch_code(d.pop("branchCode", UNSET))


        def _parse_city(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        city = _parse_city(d.pop("city", UNSET))


        def _parse_district(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        district = _parse_district(d.pop("district", UNSET))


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


        def _parse_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source = _parse_source(d.pop("source", UNSET))


        def _parse_last_checkin_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_checkin_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_checkin_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_checkin_at = _parse_last_checkin_at(d.pop("lastCheckinAt", UNSET))


        integration_member_dto = cls(
            id=id,
            member_code=member_code,
            full_name=full_name,
            status=status,
            branch_id=branch_id,
            joined_at=joined_at,
            created_at=created_at,
            updated_at=updated_at,
            phone=phone,
            email=email,
            gender=gender,
            date_of_birth=date_of_birth,
            branch_code=branch_code,
            city=city,
            district=district,
            ward=ward,
            address=address,
            source=source,
            last_checkin_at=last_checkin_at,
        )

        return integration_member_dto

