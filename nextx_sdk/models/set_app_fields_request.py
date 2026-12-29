from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.set_app_fields_request_values_type_0 import SetAppFieldsRequestValuesType0





T = TypeVar("T", bound="SetAppFieldsRequest")



@_attrs_define
class SetAppFieldsRequest:
    

    values: None | SetAppFieldsRequestValuesType0
    """ Các giá trị """





    def to_dict(self) -> dict[str, Any]:
        from ..models.set_app_fields_request_values_type_0 import SetAppFieldsRequestValuesType0 # noqa: PLC0415
        values: dict[str, Any] | None
        if isinstance(self.values, SetAppFieldsRequestValuesType0):
            values = self.values.to_dict()
        else:
            values = self.values


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "values": values,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.set_app_fields_request_values_type_0 import SetAppFieldsRequestValuesType0 # noqa: PLC0415
        d = dict(src_dict)
        def _parse_values(data: object) -> None | SetAppFieldsRequestValuesType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                values_type_0 = SetAppFieldsRequestValuesType0.from_dict(data)



                return values_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SetAppFieldsRequestValuesType0, data)

        values = _parse_values(d.pop("values"))


        set_app_fields_request = cls(
            values=values,
        )

        return set_app_fields_request

