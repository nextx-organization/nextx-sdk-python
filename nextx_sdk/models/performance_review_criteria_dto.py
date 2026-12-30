from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="PerformanceReviewCriteriaDto")



@_attrs_define
class PerformanceReviewCriteriaDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    code: None | str | Unset = UNSET
    """ Mã """
    label_vi: None | str | Unset = UNSET
    """ Tên tiếng Việt """
    label_en: None | str | Unset = UNSET
    """ Tên tiếng Anh """
    description: None | str | Unset = UNSET
    """ Mô tả """
    weight: float | Unset = UNSET
    """ Trọng số của tiêu chí """
    order: int | Unset = UNSET
    """ Thứ tự hiển thị """
    is_active: bool | Unset = UNSET
    """ Đang dùng """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        label_vi: None | str | Unset
        if isinstance(self.label_vi, Unset):
            label_vi = UNSET
        else:
            label_vi = self.label_vi

        label_en: None | str | Unset
        if isinstance(self.label_en, Unset):
            label_en = UNSET
        else:
            label_en = self.label_en

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        weight = self.weight

        order = self.order

        is_active = self.is_active


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if code is not UNSET:
            field_dict["code"] = code
        if label_vi is not UNSET:
            field_dict["labelVi"] = label_vi
        if label_en is not UNSET:
            field_dict["labelEn"] = label_en
        if description is not UNSET:
            field_dict["description"] = description
        if weight is not UNSET:
            field_dict["weight"] = weight
        if order is not UNSET:
            field_dict["order"] = order
        if is_active is not UNSET:
            field_dict["isActive"] = is_active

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


        def _parse_label_vi(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        label_vi = _parse_label_vi(d.pop("labelVi", UNSET))


        def _parse_label_en(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        label_en = _parse_label_en(d.pop("labelEn", UNSET))


        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        weight = d.pop("weight", UNSET)

        order = d.pop("order", UNSET)

        is_active = d.pop("isActive", UNSET)

        performance_review_criteria_dto = cls(
            id=id,
            code=code,
            label_vi=label_vi,
            label_en=label_en,
            description=description,
            weight=weight,
            order=order,
            is_active=is_active,
        )

        return performance_review_criteria_dto

