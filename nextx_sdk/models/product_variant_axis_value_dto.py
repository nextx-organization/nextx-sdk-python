from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="ProductVariantAxisValueDto")



@_attrs_define
class ProductVariantAxisValueDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    axis_id: UUID | Unset = UNSET
    """ Id thuộc tính tạo biến thể """
    code: None | str | Unset = UNSET
    """ Mã """
    label: None | str | Unset = UNSET
    """ Nhãn hiển thị """
    sort_order: int | Unset = UNSET
    """ Thứ tự hiển thị """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        axis_id: str | Unset = UNSET
        if not isinstance(self.axis_id, Unset):
            axis_id = str(self.axis_id)

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        label: None | str | Unset
        if isinstance(self.label, Unset):
            label = UNSET
        else:
            label = self.label

        sort_order = self.sort_order


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if axis_id is not UNSET:
            field_dict["axisId"] = axis_id
        if code is not UNSET:
            field_dict["code"] = code
        if label is not UNSET:
            field_dict["label"] = label
        if sort_order is not UNSET:
            field_dict["sortOrder"] = sort_order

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




        _axis_id = d.pop("axisId", UNSET)
        axis_id: UUID | Unset
        if isinstance(_axis_id,  Unset):
            axis_id = UNSET
        else:
            axis_id = UUID(_axis_id)




        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        def _parse_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        label = _parse_label(d.pop("label", UNSET))


        sort_order = d.pop("sortOrder", UNSET)

        product_variant_axis_value_dto = cls(
            id=id,
            axis_id=axis_id,
            code=code,
            label=label,
            sort_order=sort_order,
        )

        return product_variant_axis_value_dto

