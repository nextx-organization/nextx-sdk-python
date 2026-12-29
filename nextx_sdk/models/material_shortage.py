from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="MaterialShortage")



@_attrs_define
class MaterialShortage:
    

    component_id: UUID | Unset = UNSET
    """ Id thành phần """
    variant_id: None | Unset | UUID = UNSET
    """ Id biến thể sản phẩm """
    qty: float | Unset = UNSET
    """ Số lượng """





    def to_dict(self) -> dict[str, Any]:
        component_id: str | Unset = UNSET
        if not isinstance(self.component_id, Unset):
            component_id = str(self.component_id)

        variant_id: None | str | Unset
        if isinstance(self.variant_id, Unset):
            variant_id = UNSET
        elif isinstance(self.variant_id, UUID):
            variant_id = str(self.variant_id)
        else:
            variant_id = self.variant_id

        qty = self.qty


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if component_id is not UNSET:
            field_dict["componentId"] = component_id
        if variant_id is not UNSET:
            field_dict["variantId"] = variant_id
        if qty is not UNSET:
            field_dict["qty"] = qty

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _component_id = d.pop("componentId", UNSET)
        component_id: UUID | Unset
        if isinstance(_component_id,  Unset):
            component_id = UNSET
        else:
            component_id = UUID(_component_id)




        def _parse_variant_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                variant_id_type_0 = UUID(data)



                return variant_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        variant_id = _parse_variant_id(d.pop("variantId", UNSET))


        qty = d.pop("qty", UNSET)

        material_shortage = cls(
            component_id=component_id,
            variant_id=variant_id,
            qty=qty,
        )

        return material_shortage

