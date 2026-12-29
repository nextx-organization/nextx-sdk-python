from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID






T = TypeVar("T", bound="ClassInstructorDto")



@_attrs_define
class ClassInstructorDto:
    

    staff_user_id: UUID
    """ Id tài khoản nhân viên """
    staff_name: None | str
    """ Tên nhân viên """
    is_primary: bool
    """ Là người chính """





    def to_dict(self) -> dict[str, Any]:
        staff_user_id = str(self.staff_user_id)

        staff_name: None | str
        staff_name = self.staff_name

        is_primary = self.is_primary


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "staffUserId": staff_user_id,
            "staffName": staff_name,
            "isPrimary": is_primary,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        staff_user_id = UUID(d.pop("staffUserId"))




        def _parse_staff_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        staff_name = _parse_staff_name(d.pop("staffName"))


        is_primary = d.pop("isPrimary")

        class_instructor_dto = cls(
            staff_user_id=staff_user_id,
            staff_name=staff_name,
            is_primary=is_primary,
        )

        return class_instructor_dto

