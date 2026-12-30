from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.product_variant_axis_value_dto import ProductVariantAxisValueDto





T = TypeVar("T", bound="ProductVariantAxisDto")



@_attrs_define
class ProductVariantAxisDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    product_id: UUID | Unset = UNSET
    """ Id sản phẩm """
    axis_name: None | str | Unset = UNSET
    """ Tên thuộc tính tạo biến thể, ví dụ Màu """
    axis_order: int | Unset = UNSET
    """ Thứ tự thuộc tính """
    values: list[ProductVariantAxisValueDto] | None | Unset = UNSET
    """ Các giá trị """





    def to_dict(self) -> dict[str, Any]:
        from ..models.product_variant_axis_value_dto import ProductVariantAxisValueDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        product_id: str | Unset = UNSET
        if not isinstance(self.product_id, Unset):
            product_id = str(self.product_id)

        axis_name: None | str | Unset
        if isinstance(self.axis_name, Unset):
            axis_name = UNSET
        else:
            axis_name = self.axis_name

        axis_order = self.axis_order

        values: list[dict[str, Any]] | None | Unset
        if isinstance(self.values, Unset):
            values = UNSET
        elif isinstance(self.values, list):
            values = []
            for values_type_0_item_data in self.values:
                values_type_0_item = values_type_0_item_data.to_dict()
                values.append(values_type_0_item)


        else:
            values = self.values


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if product_id is not UNSET:
            field_dict["productId"] = product_id
        if axis_name is not UNSET:
            field_dict["axisName"] = axis_name
        if axis_order is not UNSET:
            field_dict["axisOrder"] = axis_order
        if values is not UNSET:
            field_dict["values"] = values

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.product_variant_axis_value_dto import ProductVariantAxisValueDto # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        _product_id = d.pop("productId", UNSET)
        product_id: UUID | Unset
        if isinstance(_product_id,  Unset):
            product_id = UNSET
        else:
            product_id = UUID(_product_id)




        def _parse_axis_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        axis_name = _parse_axis_name(d.pop("axisName", UNSET))


        axis_order = d.pop("axisOrder", UNSET)

        def _parse_values(data: object) -> list[ProductVariantAxisValueDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                values_type_0 = []
                _values_type_0 = data
                for values_type_0_item_data in (_values_type_0):
                    values_type_0_item = ProductVariantAxisValueDto.from_dict(values_type_0_item_data)



                    values_type_0.append(values_type_0_item)

                return values_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ProductVariantAxisValueDto] | None | Unset, data)

        values = _parse_values(d.pop("values", UNSET))


        product_variant_axis_dto = cls(
            id=id,
            product_id=product_id,
            axis_name=axis_name,
            axis_order=axis_order,
            values=values,
        )

        return product_variant_axis_dto

