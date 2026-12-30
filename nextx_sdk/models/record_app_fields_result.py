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
  from ..models.record_app_fields_result_values_type_0 import RecordAppFieldsResultValuesType0





T = TypeVar("T", bound="RecordAppFieldsResult")



@_attrs_define
class RecordAppFieldsResult:
    

    record_id: UUID | Unset = UNSET
    """ Id bản ghi """
    values: None | RecordAppFieldsResultValuesType0 | Unset = UNSET
    """ Các giá trị """





    def to_dict(self) -> dict[str, Any]:
        from ..models.record_app_fields_result_values_type_0 import RecordAppFieldsResultValuesType0 # noqa: PLC0415
        record_id: str | Unset = UNSET
        if not isinstance(self.record_id, Unset):
            record_id = str(self.record_id)

        values: dict[str, Any] | None | Unset
        if isinstance(self.values, Unset):
            values = UNSET
        elif isinstance(self.values, RecordAppFieldsResultValuesType0):
            values = self.values.to_dict()
        else:
            values = self.values


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if record_id is not UNSET:
            field_dict["recordId"] = record_id
        if values is not UNSET:
            field_dict["values"] = values

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.record_app_fields_result_values_type_0 import RecordAppFieldsResultValuesType0 # noqa: PLC0415
        d = dict(src_dict)
        _record_id = d.pop("recordId", UNSET)
        record_id: UUID | Unset
        if isinstance(_record_id,  Unset):
            record_id = UNSET
        else:
            record_id = UUID(_record_id)




        def _parse_values(data: object) -> None | RecordAppFieldsResultValuesType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                values_type_0 = RecordAppFieldsResultValuesType0.from_dict(data)



                return values_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RecordAppFieldsResultValuesType0 | Unset, data)

        values = _parse_values(d.pop("values", UNSET))


        record_app_fields_result = cls(
            record_id=record_id,
            values=values,
        )

        return record_app_fields_result

