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
  from ..models.employee_org_unit_dto import EmployeeOrgUnitDto





T = TypeVar("T", bound="EmployeeDetailDto")



@_attrs_define
class EmployeeDetailDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    code: None | str | Unset = UNSET
    """ Mã """
    full_name: None | str | Unset = UNSET
    """ Họ và tên """
    date_of_birth: datetime.date | Unset = UNSET
    """ Ngày sinh """
    gender: None | str | Unset = UNSET
    """ Giới tính """
    place_of_birth: None | str | Unset = UNSET
    """ Nơi sinh """
    permanent_address: None | str | Unset = UNSET
    """ Địa chỉ thường trú """
    temporary_address: None | str | Unset = UNSET
    """ Địa chỉ tạm trú """
    phone: None | str | Unset = UNSET
    """ Số điện thoại """
    email: None | str | Unset = UNSET
    """ Địa chỉ email """
    id_card: None | str | Unset = UNSET
    """ Số căn cước """
    id_card_issue_date: datetime.date | None | Unset = UNSET
    """ Ngày cấp căn cước """
    id_card_issue_place: None | str | Unset = UNSET
    """ Nơi cấp căn cước """
    nationality: None | str | Unset = UNSET
    """ Quốc tịch """
    ethnicity: None | str | Unset = UNSET
    """ Dân tộc """
    religion: None | str | Unset = UNSET
    """ Tôn giáo """
    education: None | str | Unset = UNSET
    """ Trình độ học vấn """
    major: None | str | Unset = UNSET
    """ Chuyên ngành """
    foreign_language: None | str | Unset = UNSET
    """ Ngoại ngữ """
    marital_status: None | str | Unset = UNSET
    """ Tình trạng hôn nhân """
    join_date: datetime.date | Unset = UNSET
    """ Ngày vào làm """
    probation_end_date: datetime.date | None | Unset = UNSET
    """ Ngày hết thử việc """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    employee_type: None | str | Unset = UNSET
    """ Loại lao động: `EMPLOYEE` nhân viên, `WORKER` công nhân """
    org_unit_id: UUID | Unset = UNSET
    """ Id phòng ban """
    org_unit: EmployeeOrgUnitDto | Unset = UNSET
    position_id: UUID | Unset = UNSET
    """ Id chức vụ """
    position_name: None | str | Unset = UNSET
    """ Tên chức vụ """
    bank_account_number: None | str | Unset = UNSET
    """ Số tài khoản ngân hàng """
    bank_name: None | str | Unset = UNSET
    """ Tên ngân hàng """
    photo_url: None | str | Unset = UNSET
    """ Đường dẫn ảnh """
    user_id: None | Unset | UUID = UNSET
    """ Id tài khoản """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    updated_at: datetime.datetime | Unset = UNSET
    """ Thời điểm cập nhật gần nhất """
    device_employee_no: None | str | Unset = UNSET
    """ Mã người dùng trên máy chấm công """





    def to_dict(self) -> dict[str, Any]:
        from ..models.employee_org_unit_dto import EmployeeOrgUnitDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        full_name: None | str | Unset
        if isinstance(self.full_name, Unset):
            full_name = UNSET
        else:
            full_name = self.full_name

        date_of_birth: str | Unset = UNSET
        if not isinstance(self.date_of_birth, Unset):
            date_of_birth = self.date_of_birth.isoformat()

        gender: None | str | Unset
        if isinstance(self.gender, Unset):
            gender = UNSET
        else:
            gender = self.gender

        place_of_birth: None | str | Unset
        if isinstance(self.place_of_birth, Unset):
            place_of_birth = UNSET
        else:
            place_of_birth = self.place_of_birth

        permanent_address: None | str | Unset
        if isinstance(self.permanent_address, Unset):
            permanent_address = UNSET
        else:
            permanent_address = self.permanent_address

        temporary_address: None | str | Unset
        if isinstance(self.temporary_address, Unset):
            temporary_address = UNSET
        else:
            temporary_address = self.temporary_address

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

        id_card: None | str | Unset
        if isinstance(self.id_card, Unset):
            id_card = UNSET
        else:
            id_card = self.id_card

        id_card_issue_date: None | str | Unset
        if isinstance(self.id_card_issue_date, Unset):
            id_card_issue_date = UNSET
        elif isinstance(self.id_card_issue_date, datetime.date):
            id_card_issue_date = self.id_card_issue_date.isoformat()
        else:
            id_card_issue_date = self.id_card_issue_date

        id_card_issue_place: None | str | Unset
        if isinstance(self.id_card_issue_place, Unset):
            id_card_issue_place = UNSET
        else:
            id_card_issue_place = self.id_card_issue_place

        nationality: None | str | Unset
        if isinstance(self.nationality, Unset):
            nationality = UNSET
        else:
            nationality = self.nationality

        ethnicity: None | str | Unset
        if isinstance(self.ethnicity, Unset):
            ethnicity = UNSET
        else:
            ethnicity = self.ethnicity

        religion: None | str | Unset
        if isinstance(self.religion, Unset):
            religion = UNSET
        else:
            religion = self.religion

        education: None | str | Unset
        if isinstance(self.education, Unset):
            education = UNSET
        else:
            education = self.education

        major: None | str | Unset
        if isinstance(self.major, Unset):
            major = UNSET
        else:
            major = self.major

        foreign_language: None | str | Unset
        if isinstance(self.foreign_language, Unset):
            foreign_language = UNSET
        else:
            foreign_language = self.foreign_language

        marital_status: None | str | Unset
        if isinstance(self.marital_status, Unset):
            marital_status = UNSET
        else:
            marital_status = self.marital_status

        join_date: str | Unset = UNSET
        if not isinstance(self.join_date, Unset):
            join_date = self.join_date.isoformat()

        probation_end_date: None | str | Unset
        if isinstance(self.probation_end_date, Unset):
            probation_end_date = UNSET
        elif isinstance(self.probation_end_date, datetime.date):
            probation_end_date = self.probation_end_date.isoformat()
        else:
            probation_end_date = self.probation_end_date

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        employee_type: None | str | Unset
        if isinstance(self.employee_type, Unset):
            employee_type = UNSET
        else:
            employee_type = self.employee_type

        org_unit_id: str | Unset = UNSET
        if not isinstance(self.org_unit_id, Unset):
            org_unit_id = str(self.org_unit_id)

        org_unit: dict[str, Any] | Unset = UNSET
        if not isinstance(self.org_unit, Unset):
            org_unit = self.org_unit.to_dict()

        position_id: str | Unset = UNSET
        if not isinstance(self.position_id, Unset):
            position_id = str(self.position_id)

        position_name: None | str | Unset
        if isinstance(self.position_name, Unset):
            position_name = UNSET
        else:
            position_name = self.position_name

        bank_account_number: None | str | Unset
        if isinstance(self.bank_account_number, Unset):
            bank_account_number = UNSET
        else:
            bank_account_number = self.bank_account_number

        bank_name: None | str | Unset
        if isinstance(self.bank_name, Unset):
            bank_name = UNSET
        else:
            bank_name = self.bank_name

        photo_url: None | str | Unset
        if isinstance(self.photo_url, Unset):
            photo_url = UNSET
        else:
            photo_url = self.photo_url

        user_id: None | str | Unset
        if isinstance(self.user_id, Unset):
            user_id = UNSET
        elif isinstance(self.user_id, UUID):
            user_id = str(self.user_id)
        else:
            user_id = self.user_id

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        device_employee_no: None | str | Unset
        if isinstance(self.device_employee_no, Unset):
            device_employee_no = UNSET
        else:
            device_employee_no = self.device_employee_no


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if code is not UNSET:
            field_dict["code"] = code
        if full_name is not UNSET:
            field_dict["fullName"] = full_name
        if date_of_birth is not UNSET:
            field_dict["dateOfBirth"] = date_of_birth
        if gender is not UNSET:
            field_dict["gender"] = gender
        if place_of_birth is not UNSET:
            field_dict["placeOfBirth"] = place_of_birth
        if permanent_address is not UNSET:
            field_dict["permanentAddress"] = permanent_address
        if temporary_address is not UNSET:
            field_dict["temporaryAddress"] = temporary_address
        if phone is not UNSET:
            field_dict["phone"] = phone
        if email is not UNSET:
            field_dict["email"] = email
        if id_card is not UNSET:
            field_dict["idCard"] = id_card
        if id_card_issue_date is not UNSET:
            field_dict["idCardIssueDate"] = id_card_issue_date
        if id_card_issue_place is not UNSET:
            field_dict["idCardIssuePlace"] = id_card_issue_place
        if nationality is not UNSET:
            field_dict["nationality"] = nationality
        if ethnicity is not UNSET:
            field_dict["ethnicity"] = ethnicity
        if religion is not UNSET:
            field_dict["religion"] = religion
        if education is not UNSET:
            field_dict["education"] = education
        if major is not UNSET:
            field_dict["major"] = major
        if foreign_language is not UNSET:
            field_dict["foreignLanguage"] = foreign_language
        if marital_status is not UNSET:
            field_dict["maritalStatus"] = marital_status
        if join_date is not UNSET:
            field_dict["joinDate"] = join_date
        if probation_end_date is not UNSET:
            field_dict["probationEndDate"] = probation_end_date
        if status is not UNSET:
            field_dict["status"] = status
        if employee_type is not UNSET:
            field_dict["employeeType"] = employee_type
        if org_unit_id is not UNSET:
            field_dict["orgUnitId"] = org_unit_id
        if org_unit is not UNSET:
            field_dict["orgUnit"] = org_unit
        if position_id is not UNSET:
            field_dict["positionId"] = position_id
        if position_name is not UNSET:
            field_dict["positionName"] = position_name
        if bank_account_number is not UNSET:
            field_dict["bankAccountNumber"] = bank_account_number
        if bank_name is not UNSET:
            field_dict["bankName"] = bank_name
        if photo_url is not UNSET:
            field_dict["photoUrl"] = photo_url
        if user_id is not UNSET:
            field_dict["userId"] = user_id
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if device_employee_no is not UNSET:
            field_dict["deviceEmployeeNo"] = device_employee_no

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.employee_org_unit_dto import EmployeeOrgUnitDto # noqa: PLC0415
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


        def _parse_full_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        full_name = _parse_full_name(d.pop("fullName", UNSET))


        _date_of_birth = d.pop("dateOfBirth", UNSET)
        date_of_birth: datetime.date | Unset
        if isinstance(_date_of_birth,  Unset):
            date_of_birth = UNSET
        else:
            date_of_birth = datetime.date.fromisoformat(_date_of_birth)




        def _parse_gender(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gender = _parse_gender(d.pop("gender", UNSET))


        def _parse_place_of_birth(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        place_of_birth = _parse_place_of_birth(d.pop("placeOfBirth", UNSET))


        def _parse_permanent_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        permanent_address = _parse_permanent_address(d.pop("permanentAddress", UNSET))


        def _parse_temporary_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        temporary_address = _parse_temporary_address(d.pop("temporaryAddress", UNSET))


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


        def _parse_id_card(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        id_card = _parse_id_card(d.pop("idCard", UNSET))


        def _parse_id_card_issue_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                id_card_issue_date_type_0 = datetime.date.fromisoformat(data)



                return id_card_issue_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        id_card_issue_date = _parse_id_card_issue_date(d.pop("idCardIssueDate", UNSET))


        def _parse_id_card_issue_place(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        id_card_issue_place = _parse_id_card_issue_place(d.pop("idCardIssuePlace", UNSET))


        def _parse_nationality(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        nationality = _parse_nationality(d.pop("nationality", UNSET))


        def _parse_ethnicity(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ethnicity = _parse_ethnicity(d.pop("ethnicity", UNSET))


        def _parse_religion(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        religion = _parse_religion(d.pop("religion", UNSET))


        def _parse_education(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        education = _parse_education(d.pop("education", UNSET))


        def _parse_major(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        major = _parse_major(d.pop("major", UNSET))


        def _parse_foreign_language(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        foreign_language = _parse_foreign_language(d.pop("foreignLanguage", UNSET))


        def _parse_marital_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        marital_status = _parse_marital_status(d.pop("maritalStatus", UNSET))


        _join_date = d.pop("joinDate", UNSET)
        join_date: datetime.date | Unset
        if isinstance(_join_date,  Unset):
            join_date = UNSET
        else:
            join_date = datetime.date.fromisoformat(_join_date)




        def _parse_probation_end_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                probation_end_date_type_0 = datetime.date.fromisoformat(data)



                return probation_end_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        probation_end_date = _parse_probation_end_date(d.pop("probationEndDate", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_employee_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        employee_type = _parse_employee_type(d.pop("employeeType", UNSET))


        _org_unit_id = d.pop("orgUnitId", UNSET)
        org_unit_id: UUID | Unset
        if isinstance(_org_unit_id,  Unset):
            org_unit_id = UNSET
        else:
            org_unit_id = UUID(_org_unit_id)




        _org_unit = d.pop("orgUnit", UNSET)
        org_unit: EmployeeOrgUnitDto | Unset
        if isinstance(_org_unit,  Unset):
            org_unit = UNSET
        else:
            org_unit = EmployeeOrgUnitDto.from_dict(_org_unit)




        _position_id = d.pop("positionId", UNSET)
        position_id: UUID | Unset
        if isinstance(_position_id,  Unset):
            position_id = UNSET
        else:
            position_id = UUID(_position_id)




        def _parse_position_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        position_name = _parse_position_name(d.pop("positionName", UNSET))


        def _parse_bank_account_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bank_account_number = _parse_bank_account_number(d.pop("bankAccountNumber", UNSET))


        def _parse_bank_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bank_name = _parse_bank_name(d.pop("bankName", UNSET))


        def _parse_photo_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        photo_url = _parse_photo_url(d.pop("photoUrl", UNSET))


        def _parse_user_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                user_id_type_0 = UUID(data)



                return user_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        user_id = _parse_user_id(d.pop("userId", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        _updated_at = d.pop("updatedAt", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at,  Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)




        def _parse_device_employee_no(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        device_employee_no = _parse_device_employee_no(d.pop("deviceEmployeeNo", UNSET))


        employee_detail_dto = cls(
            id=id,
            code=code,
            full_name=full_name,
            date_of_birth=date_of_birth,
            gender=gender,
            place_of_birth=place_of_birth,
            permanent_address=permanent_address,
            temporary_address=temporary_address,
            phone=phone,
            email=email,
            id_card=id_card,
            id_card_issue_date=id_card_issue_date,
            id_card_issue_place=id_card_issue_place,
            nationality=nationality,
            ethnicity=ethnicity,
            religion=religion,
            education=education,
            major=major,
            foreign_language=foreign_language,
            marital_status=marital_status,
            join_date=join_date,
            probation_end_date=probation_end_date,
            status=status,
            employee_type=employee_type,
            org_unit_id=org_unit_id,
            org_unit=org_unit,
            position_id=position_id,
            position_name=position_name,
            bank_account_number=bank_account_number,
            bank_name=bank_name,
            photo_url=photo_url,
            user_id=user_id,
            created_at=created_at,
            updated_at=updated_at,
            device_employee_no=device_employee_no,
        )

        return employee_detail_dto

