from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.contact_returning_note_dto import ContactReturningNoteDto
  from ..models.contact_returning_of_dto import ContactReturningOfDto
  from ..models.contact_returning_orders_dto import ContactReturningOrdersDto





T = TypeVar("T", bound="ContactReturningOfDetailDto")



@_attrs_define
class ContactReturningOfDetailDto:
    

    contact: ContactReturningOfDto | Unset = UNSET
    notes: list[ContactReturningNoteDto] | None | Unset = UNSET
    """ Ghi chú """
    orders: ContactReturningOrdersDto | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.contact_returning_note_dto import ContactReturningNoteDto # noqa: PLC0415
        from ..models.contact_returning_of_dto import ContactReturningOfDto # noqa: PLC0415
        from ..models.contact_returning_orders_dto import ContactReturningOrdersDto # noqa: PLC0415
        contact: dict[str, Any] | Unset = UNSET
        if not isinstance(self.contact, Unset):
            contact = self.contact.to_dict()

        notes: list[dict[str, Any]] | None | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        elif isinstance(self.notes, list):
            notes = []
            for notes_type_0_item_data in self.notes:
                notes_type_0_item = notes_type_0_item_data.to_dict()
                notes.append(notes_type_0_item)


        else:
            notes = self.notes

        orders: dict[str, Any] | Unset = UNSET
        if not isinstance(self.orders, Unset):
            orders = self.orders.to_dict()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if contact is not UNSET:
            field_dict["contact"] = contact
        if notes is not UNSET:
            field_dict["notes"] = notes
        if orders is not UNSET:
            field_dict["orders"] = orders

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.contact_returning_note_dto import ContactReturningNoteDto # noqa: PLC0415
        from ..models.contact_returning_of_dto import ContactReturningOfDto # noqa: PLC0415
        from ..models.contact_returning_orders_dto import ContactReturningOrdersDto # noqa: PLC0415
        d = dict(src_dict)
        _contact = d.pop("contact", UNSET)
        contact: ContactReturningOfDto | Unset
        if isinstance(_contact,  Unset):
            contact = UNSET
        else:
            contact = ContactReturningOfDto.from_dict(_contact)




        def _parse_notes(data: object) -> list[ContactReturningNoteDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                notes_type_0 = []
                _notes_type_0 = data
                for notes_type_0_item_data in (_notes_type_0):
                    notes_type_0_item = ContactReturningNoteDto.from_dict(notes_type_0_item_data)



                    notes_type_0.append(notes_type_0_item)

                return notes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ContactReturningNoteDto] | None | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        _orders = d.pop("orders", UNSET)
        orders: ContactReturningOrdersDto | Unset
        if isinstance(_orders,  Unset):
            orders = UNSET
        else:
            orders = ContactReturningOrdersDto.from_dict(_orders)




        contact_returning_of_detail_dto = cls(
            contact=contact,
            notes=notes,
            orders=orders,
        )

        return contact_returning_of_detail_dto

