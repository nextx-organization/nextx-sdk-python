from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID






T = TypeVar("T", bound="ContactCallStatsRequest")



@_attrs_define
class ContactCallStatsRequest:
    

    contact_ids: list[UUID] | None
    """ Id các khách hàng trong CRM """





    def to_dict(self) -> dict[str, Any]:
        contact_ids: list[str] | None
        if isinstance(self.contact_ids, list):
            contact_ids = []
            for contact_ids_type_0_item_data in self.contact_ids:
                contact_ids_type_0_item = str(contact_ids_type_0_item_data)
                contact_ids.append(contact_ids_type_0_item)


        else:
            contact_ids = self.contact_ids


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "contactIds": contact_ids,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_contact_ids(data: object) -> list[UUID] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                contact_ids_type_0 = []
                _contact_ids_type_0 = data
                for contact_ids_type_0_item_data in (_contact_ids_type_0):
                    contact_ids_type_0_item = UUID(contact_ids_type_0_item_data)



                    contact_ids_type_0.append(contact_ids_type_0_item)

                return contact_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None, data)

        contact_ids = _parse_contact_ids(d.pop("contactIds"))


        contact_call_stats_request = cls(
            contact_ids=contact_ids,
        )

        return contact_call_stats_request

