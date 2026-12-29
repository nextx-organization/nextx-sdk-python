from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="KitComponentSerialRequest")



@_attrs_define
class KitComponentSerialRequest:
    

    serials: list[str] | None
    """ Các số serial """
    component_sku_id: UUID | Unset = UNSET
    """ Id mã hàng thành phần """





    def to_dict(self) -> dict[str, Any]:
        serials: list[str] | None
        if isinstance(self.serials, list):
            serials = self.serials


        else:
            serials = self.serials

        component_sku_id: str | Unset = UNSET
        if not isinstance(self.component_sku_id, Unset):
            component_sku_id = str(self.component_sku_id)


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "serials": serials,
        })
        if component_sku_id is not UNSET:
            field_dict["componentSkuId"] = component_sku_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_serials(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                serials_type_0 = cast(list[str], data)

                return serials_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        serials = _parse_serials(d.pop("serials"))


        _component_sku_id = d.pop("componentSkuId", UNSET)
        component_sku_id: UUID | Unset
        if isinstance(_component_sku_id,  Unset):
            component_sku_id = UNSET
        else:
            component_sku_id = UUID(_component_sku_id)




        kit_component_serial_request = cls(
            serials=serials,
            component_sku_id=component_sku_id,
        )

        return kit_component_serial_request

