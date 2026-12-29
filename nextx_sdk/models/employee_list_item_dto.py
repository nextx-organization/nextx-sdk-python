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






T = TypeVar("T", bound="EmployeeListItemDto")



@_attrs_define
class EmployeeListItemDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    code: None | str | Unset = UNSET
    """ Mã """
    full_name: None | str | Unset = UNSET
    """ Họ và tên """
    date_of_birth: datetime.date | Unset = UNSET
    """ Ngày sinh """
    phone: None | str | Unset = UNSET
    """ Số điện thoại """
    email: None | str | Unset = UNSET
    """ Địa chỉ email """
    department_name: None | str | Unset = UNSET
    """ Tên phòng ban """
    position_name: None | str | Unset = UNSET
    """ Tên chức vụ """
    employee_type: None | str | Unset = UNSET
    """ Loại lao động: `EMPLOYEE` nhân viên, `WORKER` công nhân """
    join_date: datetime.date | Unset = UNSET
    """ Ngày vào làm """
    probation_end_date: datetime.date | None | Unset = UNSET
    """ Ngày hết thử việc """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    status_color: None | str | Unset = UNSET
    """ Màu của trạng thái """
    user_id: None | Unset | UUID = UNSET
    """ Id tài khoản """
    termination_date: datetime.date | None | Unset = UNSET
    """ Ngày nghỉ việc """
    gender: None | str | Unset = UNSET
    """ Giới tính """
    place_of_birth: None | str | Unset = UNSET
    """ Nơi sinh """
    permanent_address: None | str | Unset = UNSET
    """ Địa chỉ thường trú """
    temporary_address: None | str | Unset = UNSET
    """ Địa chỉ tạm trú """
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
    contract_signed_date: datetime.date | None | Unset = UNSET
    """ Ngày ký hợp đồng """
    branch: None | str | Unset = UNSET
    """ Chi nhánh """
    division: None | str | Unset = UNSET
    """ Khối """
    group_name: None | str | Unset = UNSET
    """ Tên nhóm """
    team: None | str | Unset = UNSET
    """ Đội """
    department: None | str | Unset = UNSET
    """ Phòng ban """
    section: None | str | Unset = UNSET
    """ Bộ phận """
    cost_center: None | str | Unset = UNSET
    """ Trung tâm chi phí """
    work_type: None | str | Unset = UNSET
    """ Hình thức làm việc """
    bank_account_number: None | str | Unset = UNSET
    """ Số tài khoản ngân hàng """
    bank_name: None | str | Unset = UNSET
    """ Tên ngân hàng """
    photo_url: None | str | Unset = UNSET
    """ Đường dẫn ảnh """
    device_employee_no: None | str | Unset = UNSET
    """ Mã người dùng trên máy chấm công """





    def to_dict(self) -> dict[str, Any]:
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

        department_name: None | str | Unset
        if isinstance(self.department_name, Unset):
            department_name = UNSET
        else:
            department_name = self.department_name

        position_name: None | str | Unset
        if isinstance(self.position_name, Unset):
            position_name = UNSET
        else:
            position_name = self.position_name

        employee_type: None | str | Unset
        if isinstance(self.employee_type, Unset):
            employee_type = UNSET
        else:
            employee_type = self.employee_type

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

        status_color: None | str | Unset
        if isinstance(self.status_color, Unset):
            status_color = UNSET
        else:
            status_color = self.status_color

        user_id: None | str | Unset
        if isinstance(self.user_id, Unset):
            user_id = UNSET
        elif isinstance(self.user_id, UUID):
            user_id = str(self.user_id)
        else:
            user_id = self.user_id

        termination_date: None | str | Unset
        if isinstance(self.termination_date, Unset):
            termination_date = UNSET
        elif isinstance(self.termination_date, datetime.date):
            termination_date = self.termination_date.isoformat()
        else:
            termination_date = self.termination_date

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

        contract_signed_date: None | str | Unset
        if isinstance(self.contract_signed_date, Unset):
            contract_signed_date = UNSET
        elif isinstance(self.contract_signed_date, datetime.date):
            contract_signed_date = self.contract_signed_date.isoformat()
        else:
            contract_signed_date = self.contract_signed_date

        branch: None | str | Unset
        if isinstance(self.branch, Unset):
            branch = UNSET
        else:
            branch = self.branch

        division: None | str | Unset
        if isinstance(self.division, Unset):
            division = UNSET
        else:
            division = self.division

        group_name: None | str | Unset
        if isinstance(self.group_name, Unset):
            group_name = UNSET
        else:
            group_name = self.group_name

        team: None | str | Unset
        if isinstance(self.team, Unset):
            team = UNSET
        else:
            team = self.team

        department: None | str | Unset
        if isinstance(self.department, Unset):
            department = UNSET
        else:
            department = self.department

        section: None | str | Unset
        if isinstance(self.section, Unset):
            section = UNSET
        else:
            section = self.section

        cost_center: None | str | Unset
        if isinstance(self.cost_center, Unset):
            cost_center = UNSET
        else:
            cost_center = self.cost_center

        work_type: None | str | Unset
        if isinstance(self.work_type, Unset):
            work_type = UNSET
        else:
            work_type = self.work_type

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
        if phone is not UNSET:
            field_dict["phone"] = phone
        if email is not UNSET:
            field_dict["email"] = email
        if department_name is not UNSET:
            field_dict["departmentName"] = department_name
        if position_name is not UNSET:
            field_dict["positionName"] = position_name
        if employee_type is not UNSET:
            field_dict["employeeType"] = employee_type
        if join_date is not UNSET:
            field_dict["joinDate"] = join_date
        if probation_end_date is not UNSET:
            field_dict["probationEndDate"] = probation_end_date
        if status is not UNSET:
            field_dict["status"] = status
        if status_color is not UNSET:
            field_dict["statusColor"] = status_color
        if user_id is not UNSET:
            field_dict["userId"] = user_id
        if termination_date is not UNSET:
            field_dict["terminationDate"] = termination_date
        if gender is not UNSET:
            field_dict["gender"] = gender
        if place_of_birth is not UNSET:
            field_dict["placeOfBirth"] = place_of_birth
        if permanent_address is not UNSET:
            field_dict["permanentAddress"] = permanent_address
        if temporary_address is not UNSET:
            field_dict["temporaryAddress"] = temporary_address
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
        if contract_signed_date is not UNSET:
            field_dict["contractSignedDate"] = contract_signed_date
        if branch is not UNSET:
            field_dict["branch"] = branch
        if division is not UNSET:
            field_dict["division"] = division
        if group_name is not UNSET:
            field_dict["groupName"] = group_name
        if team is not UNSET:
            field_dict["team"] = team
        if department is not UNSET:
            field_dict["department"] = department
        if section is not UNSET:
            field_dict["section"] = section
        if cost_center is not UNSET:
            field_dict["costCenter"] = cost_center
        if work_type is not UNSET:
            field_dict["workType"] = work_type
        if bank_account_number is not UNSET:
            field_dict["bankAccountNumber"] = bank_account_number
        if bank_name is not UNSET:
            field_dict["bankName"] = bank_name
        if photo_url is not UNSET:
            field_dict["photoUrl"] = photo_url
        if device_employee_no is not UNSET:
            field_dict["deviceEmployeeNo"] = device_employee_no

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


        def _parse_department_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        department_name = _parse_department_name(d.pop("departmentName", UNSET))


        def _parse_position_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        position_name = _parse_position_name(d.pop("positionName", UNSET))


        def _parse_employee_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        employee_type = _parse_employee_type(d.pop("employeeType", UNSET))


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


        def _parse_status_color(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status_color = _parse_status_color(d.pop("statusColor", UNSET))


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


        def _parse_termination_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                termination_date_type_0 = datetime.date.fromisoformat(data)



                return termination_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        termination_date = _parse_termination_date(d.pop("terminationDate", UNSET))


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


        def _parse_contract_signed_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                contract_signed_date_type_0 = datetime.date.fromisoformat(data)



                return contract_signed_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        contract_signed_date = _parse_contract_signed_date(d.pop("contractSignedDate", UNSET))


        def _parse_branch(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        branch = _parse_branch(d.pop("branch", UNSET))


        def _parse_division(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        division = _parse_division(d.pop("division", UNSET))


        def _parse_group_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        group_name = _parse_group_name(d.pop("groupName", UNSET))


        def _parse_team(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        team = _parse_team(d.pop("team", UNSET))


        def _parse_department(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        department = _parse_department(d.pop("department", UNSET))


        def _parse_section(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        section = _parse_section(d.pop("section", UNSET))


        def _parse_cost_center(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cost_center = _parse_cost_center(d.pop("costCenter", UNSET))


        def _parse_work_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        work_type = _parse_work_type(d.pop("workType", UNSET))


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


        def _parse_device_employee_no(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        device_employee_no = _parse_device_employee_no(d.pop("deviceEmployeeNo", UNSET))


        employee_list_item_dto = cls(
            id=id,
            code=code,
            full_name=full_name,
            date_of_birth=date_of_birth,
            phone=phone,
            email=email,
            department_name=department_name,
            position_name=position_name,
            employee_type=employee_type,
            join_date=join_date,
            probation_end_date=probation_end_date,
            status=status,
            status_color=status_color,
            user_id=user_id,
            termination_date=termination_date,
            gender=gender,
            place_of_birth=place_of_birth,
            permanent_address=permanent_address,
            temporary_address=temporary_address,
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
            contract_signed_date=contract_signed_date,
            branch=branch,
            division=division,
            group_name=group_name,
            team=team,
            department=department,
            section=section,
            cost_center=cost_center,
            work_type=work_type,
            bank_account_number=bank_account_number,
            bank_name=bank_name,
            photo_url=photo_url,
            device_employee_no=device_employee_no,
        )

        return employee_list_item_dto

