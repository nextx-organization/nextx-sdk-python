from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="TrainingCourseListItemDto")



@_attrs_define
class TrainingCourseListItemDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    code: None | str | Unset = UNSET
    """ Mã """
    title: None | str | Unset = UNSET
    """ Tiêu đề """
    category: None | str | Unset = UNSET
    """ Nhóm khoá đào tạo """
    material_type: None | str | Unset = UNSET
    """ Loại tài liệu: `VIDEO`, `PDF`, `ARTICLE`, `EXTERNAL_LMS`, `OTHER` """
    duration_minutes: int | Unset = UNSET
    """ Thời lượng, phút """
    is_required: bool | Unset = UNSET
    """ Bắt buộc """
    target_employee_type: None | str | Unset = UNSET
    """ Đối tượng học: `ANY` tất cả, `STAFF` nhân viên văn phòng, `WORKER` công nhân """
    is_active: bool | Unset = UNSET
    """ Đang dùng """
    enrollment_count: int | Unset = UNSET
    """ Số lượt ghi danh """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        title: None | str | Unset
        if isinstance(self.title, Unset):
            title = UNSET
        else:
            title = self.title

        category: None | str | Unset
        if isinstance(self.category, Unset):
            category = UNSET
        else:
            category = self.category

        material_type: None | str | Unset
        if isinstance(self.material_type, Unset):
            material_type = UNSET
        else:
            material_type = self.material_type

        duration_minutes = self.duration_minutes

        is_required = self.is_required

        target_employee_type: None | str | Unset
        if isinstance(self.target_employee_type, Unset):
            target_employee_type = UNSET
        else:
            target_employee_type = self.target_employee_type

        is_active = self.is_active

        enrollment_count = self.enrollment_count


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if code is not UNSET:
            field_dict["code"] = code
        if title is not UNSET:
            field_dict["title"] = title
        if category is not UNSET:
            field_dict["category"] = category
        if material_type is not UNSET:
            field_dict["materialType"] = material_type
        if duration_minutes is not UNSET:
            field_dict["durationMinutes"] = duration_minutes
        if is_required is not UNSET:
            field_dict["isRequired"] = is_required
        if target_employee_type is not UNSET:
            field_dict["targetEmployeeType"] = target_employee_type
        if is_active is not UNSET:
            field_dict["isActive"] = is_active
        if enrollment_count is not UNSET:
            field_dict["enrollmentCount"] = enrollment_count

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


        def _parse_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        title = _parse_title(d.pop("title", UNSET))


        def _parse_category(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        category = _parse_category(d.pop("category", UNSET))


        def _parse_material_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        material_type = _parse_material_type(d.pop("materialType", UNSET))


        duration_minutes = d.pop("durationMinutes", UNSET)

        is_required = d.pop("isRequired", UNSET)

        def _parse_target_employee_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        target_employee_type = _parse_target_employee_type(d.pop("targetEmployeeType", UNSET))


        is_active = d.pop("isActive", UNSET)

        enrollment_count = d.pop("enrollmentCount", UNSET)

        training_course_list_item_dto = cls(
            id=id,
            code=code,
            title=title,
            category=category,
            material_type=material_type,
            duration_minutes=duration_minutes,
            is_required=is_required,
            target_employee_type=target_employee_type,
            is_active=is_active,
            enrollment_count=enrollment_count,
        )

        return training_course_list_item_dto

