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






T = TypeVar("T", bound="TrainingEnrollmentDto")



@_attrs_define
class TrainingEnrollmentDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    employee_id: UUID | Unset = UNSET
    """ Id nhân viên """
    employee_code: None | str | Unset = UNSET
    """ Mã nhân viên """
    employee_name: None | str | Unset = UNSET
    """ Tên nhân viên """
    course_id: UUID | Unset = UNSET
    """ Id khoá đào tạo """
    course_code: None | str | Unset = UNSET
    """ Mã khoá đào tạo """
    course_title: None | str | Unset = UNSET
    """ Tên khoá đào tạo """
    course_category: None | str | Unset = UNSET
    """ Nhóm khoá đào tạo """
    material_url: None | str | Unset = UNSET
    """ Đường dẫn tài liệu học """
    material_type: None | str | Unset = UNSET
    """ Loại tài liệu: `VIDEO`, `PDF`, `ARTICLE`, `EXTERNAL_LMS`, `OTHER` """
    duration_minutes: int | Unset = UNSET
    """ Thời lượng, phút """
    enrollment_source: None | str | Unset = UNSET
    """ Cách ghi danh: tự đăng ký, nhân sự giao hoặc bắt buộc tự động """
    assigned_by: None | Unset | UUID = UNSET
    """ Id người giao khoá học """
    assigned_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm giao """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    started_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm bắt đầu """
    completed_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm hoàn tất """
    due_date: datetime.date | None | Unset = UNSET
    """ Ngày đến hạn """
    completion_note: None | str | Unset = UNSET
    """ Ghi chú khi hoàn thành """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        employee_id: str | Unset = UNSET
        if not isinstance(self.employee_id, Unset):
            employee_id = str(self.employee_id)

        employee_code: None | str | Unset
        if isinstance(self.employee_code, Unset):
            employee_code = UNSET
        else:
            employee_code = self.employee_code

        employee_name: None | str | Unset
        if isinstance(self.employee_name, Unset):
            employee_name = UNSET
        else:
            employee_name = self.employee_name

        course_id: str | Unset = UNSET
        if not isinstance(self.course_id, Unset):
            course_id = str(self.course_id)

        course_code: None | str | Unset
        if isinstance(self.course_code, Unset):
            course_code = UNSET
        else:
            course_code = self.course_code

        course_title: None | str | Unset
        if isinstance(self.course_title, Unset):
            course_title = UNSET
        else:
            course_title = self.course_title

        course_category: None | str | Unset
        if isinstance(self.course_category, Unset):
            course_category = UNSET
        else:
            course_category = self.course_category

        material_url: None | str | Unset
        if isinstance(self.material_url, Unset):
            material_url = UNSET
        else:
            material_url = self.material_url

        material_type: None | str | Unset
        if isinstance(self.material_type, Unset):
            material_type = UNSET
        else:
            material_type = self.material_type

        duration_minutes = self.duration_minutes

        enrollment_source: None | str | Unset
        if isinstance(self.enrollment_source, Unset):
            enrollment_source = UNSET
        else:
            enrollment_source = self.enrollment_source

        assigned_by: None | str | Unset
        if isinstance(self.assigned_by, Unset):
            assigned_by = UNSET
        elif isinstance(self.assigned_by, UUID):
            assigned_by = str(self.assigned_by)
        else:
            assigned_by = self.assigned_by

        assigned_at: None | str | Unset
        if isinstance(self.assigned_at, Unset):
            assigned_at = UNSET
        elif isinstance(self.assigned_at, datetime.datetime):
            assigned_at = self.assigned_at.isoformat()
        else:
            assigned_at = self.assigned_at

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        started_at: None | str | Unset
        if isinstance(self.started_at, Unset):
            started_at = UNSET
        elif isinstance(self.started_at, datetime.datetime):
            started_at = self.started_at.isoformat()
        else:
            started_at = self.started_at

        completed_at: None | str | Unset
        if isinstance(self.completed_at, Unset):
            completed_at = UNSET
        elif isinstance(self.completed_at, datetime.datetime):
            completed_at = self.completed_at.isoformat()
        else:
            completed_at = self.completed_at

        due_date: None | str | Unset
        if isinstance(self.due_date, Unset):
            due_date = UNSET
        elif isinstance(self.due_date, datetime.date):
            due_date = self.due_date.isoformat()
        else:
            due_date = self.due_date

        completion_note: None | str | Unset
        if isinstance(self.completion_note, Unset):
            completion_note = UNSET
        else:
            completion_note = self.completion_note

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if employee_id is not UNSET:
            field_dict["employeeId"] = employee_id
        if employee_code is not UNSET:
            field_dict["employeeCode"] = employee_code
        if employee_name is not UNSET:
            field_dict["employeeName"] = employee_name
        if course_id is not UNSET:
            field_dict["courseId"] = course_id
        if course_code is not UNSET:
            field_dict["courseCode"] = course_code
        if course_title is not UNSET:
            field_dict["courseTitle"] = course_title
        if course_category is not UNSET:
            field_dict["courseCategory"] = course_category
        if material_url is not UNSET:
            field_dict["materialUrl"] = material_url
        if material_type is not UNSET:
            field_dict["materialType"] = material_type
        if duration_minutes is not UNSET:
            field_dict["durationMinutes"] = duration_minutes
        if enrollment_source is not UNSET:
            field_dict["enrollmentSource"] = enrollment_source
        if assigned_by is not UNSET:
            field_dict["assignedBy"] = assigned_by
        if assigned_at is not UNSET:
            field_dict["assignedAt"] = assigned_at
        if status is not UNSET:
            field_dict["status"] = status
        if started_at is not UNSET:
            field_dict["startedAt"] = started_at
        if completed_at is not UNSET:
            field_dict["completedAt"] = completed_at
        if due_date is not UNSET:
            field_dict["dueDate"] = due_date
        if completion_note is not UNSET:
            field_dict["completionNote"] = completion_note
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at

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




        _employee_id = d.pop("employeeId", UNSET)
        employee_id: UUID | Unset
        if isinstance(_employee_id,  Unset):
            employee_id = UNSET
        else:
            employee_id = UUID(_employee_id)




        def _parse_employee_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        employee_code = _parse_employee_code(d.pop("employeeCode", UNSET))


        def _parse_employee_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        employee_name = _parse_employee_name(d.pop("employeeName", UNSET))


        _course_id = d.pop("courseId", UNSET)
        course_id: UUID | Unset
        if isinstance(_course_id,  Unset):
            course_id = UNSET
        else:
            course_id = UUID(_course_id)




        def _parse_course_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        course_code = _parse_course_code(d.pop("courseCode", UNSET))


        def _parse_course_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        course_title = _parse_course_title(d.pop("courseTitle", UNSET))


        def _parse_course_category(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        course_category = _parse_course_category(d.pop("courseCategory", UNSET))


        def _parse_material_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        material_url = _parse_material_url(d.pop("materialUrl", UNSET))


        def _parse_material_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        material_type = _parse_material_type(d.pop("materialType", UNSET))


        duration_minutes = d.pop("durationMinutes", UNSET)

        def _parse_enrollment_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        enrollment_source = _parse_enrollment_source(d.pop("enrollmentSource", UNSET))


        def _parse_assigned_by(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                assigned_by_type_0 = UUID(data)



                return assigned_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        assigned_by = _parse_assigned_by(d.pop("assignedBy", UNSET))


        def _parse_assigned_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                assigned_at_type_0 = datetime.datetime.fromisoformat(data)



                return assigned_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        assigned_at = _parse_assigned_at(d.pop("assignedAt", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_started_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                started_at_type_0 = datetime.datetime.fromisoformat(data)



                return started_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        started_at = _parse_started_at(d.pop("startedAt", UNSET))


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


        def _parse_due_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                due_date_type_0 = datetime.date.fromisoformat(data)



                return due_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        due_date = _parse_due_date(d.pop("dueDate", UNSET))


        def _parse_completion_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        completion_note = _parse_completion_note(d.pop("completionNote", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        training_enrollment_dto = cls(
            id=id,
            employee_id=employee_id,
            employee_code=employee_code,
            employee_name=employee_name,
            course_id=course_id,
            course_code=course_code,
            course_title=course_title,
            course_category=course_category,
            material_url=material_url,
            material_type=material_type,
            duration_minutes=duration_minutes,
            enrollment_source=enrollment_source,
            assigned_by=assigned_by,
            assigned_at=assigned_at,
            status=status,
            started_at=started_at,
            completed_at=completed_at,
            due_date=due_date,
            completion_note=completion_note,
            created_at=created_at,
        )

        return training_enrollment_dto

