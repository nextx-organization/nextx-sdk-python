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
  from ..models.contact_app_fields_result_values_type_0 import ContactAppFieldsResultValuesType0





T = TypeVar("T", bound="ContactAppFieldsResult")



@_attrs_define
class ContactAppFieldsResult:
    

    contact_id: UUID | Unset = UNSET
    """ Id khách hàng trong CRM """
    values: ContactAppFieldsResultValuesType0 | None | Unset = UNSET
    """ Các giá trị """





    def to_dict(self) -> dict[str, Any]:
        from ..models.contact_app_fields_result_values_type_0 import ContactAppFieldsResultValuesType0 # noqa: PLC0415
        contact_id: str | Unset = UNSET
        if not isinstance(self.contact_id, Unset):
            contact_id = str(self.contact_id)

        values: dict[str, Any] | None | Unset
        if isinstance(self.values, Unset):
            values = UNSET
        elif isinstance(self.values, ContactAppFieldsResultValuesType0):
            values = self.values.to_dict()
        else:
            values = self.values


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if contact_id is not UNSET:
            field_dict["contactId"] = contact_id
        if values is not UNSET:
            field_dict["values"] = values

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.contact_app_fields_result_values_type_0 import ContactAppFieldsResultValuesType0 # noqa: PLC0415
        d = dict(src_dict)
        _contact_id = d.pop("contactId", UNSET)
        contact_id: UUID | Unset
        if isinstance(_contact_id,  Unset):
            contact_id = UNSET
        else:
            contact_id = UUID(_contact_id)




        def _parse_values(data: object) -> ContactAppFieldsResultValuesType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                values_type_0 = ContactAppFieldsResultValuesType0.from_dict(data)



                return values_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ContactAppFieldsResultValuesType0 | None | Unset, data)

        values = _parse_values(d.pop("values", UNSET))


        contact_app_fields_result = cls(
            contact_id=contact_id,
            values=values,
        )

        return contact_app_fields_result

