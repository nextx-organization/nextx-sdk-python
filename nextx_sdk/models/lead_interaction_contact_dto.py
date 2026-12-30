from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.lead_interaction_item_dto import LeadInteractionItemDto





T = TypeVar("T", bound="LeadInteractionContactDto")



@_attrs_define
class LeadInteractionContactDto:
    

    contact_id: UUID | Unset = UNSET
    """ Id khách hàng trong CRM """
    contact_code: None | str | Unset = UNSET
    """ Mã khách """
    contact_name: None | str | Unset = UNSET
    """ Tên khách """
    current_status_id: None | Unset | UUID = UNSET
    total: int | Unset = UNSET
    """ Tổng cộng """
    last_at: datetime.datetime | Unset = UNSET
    """ Lần gần nhất """
    items: list[LeadInteractionItemDto] | None | Unset = UNSET
    """ Danh sách các dòng """





    def to_dict(self) -> dict[str, Any]:
        from ..models.lead_interaction_item_dto import LeadInteractionItemDto # noqa: PLC0415
        contact_id: str | Unset = UNSET
        if not isinstance(self.contact_id, Unset):
            contact_id = str(self.contact_id)

        contact_code: None | str | Unset
        if isinstance(self.contact_code, Unset):
            contact_code = UNSET
        else:
            contact_code = self.contact_code

        contact_name: None | str | Unset
        if isinstance(self.contact_name, Unset):
            contact_name = UNSET
        else:
            contact_name = self.contact_name

        current_status_id: None | str | Unset
        if isinstance(self.current_status_id, Unset):
            current_status_id = UNSET
        elif isinstance(self.current_status_id, UUID):
            current_status_id = str(self.current_status_id)
        else:
            current_status_id = self.current_status_id

        total = self.total

        last_at: str | Unset = UNSET
        if not isinstance(self.last_at, Unset):
            last_at = self.last_at.isoformat()

        items: list[dict[str, Any]] | None | Unset
        if isinstance(self.items, Unset):
            items = UNSET
        elif isinstance(self.items, list):
            items = []
            for items_type_0_item_data in self.items:
                items_type_0_item = items_type_0_item_data.to_dict()
                items.append(items_type_0_item)


        else:
            items = self.items


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if contact_id is not UNSET:
            field_dict["contactId"] = contact_id
        if contact_code is not UNSET:
            field_dict["contactCode"] = contact_code
        if contact_name is not UNSET:
            field_dict["contactName"] = contact_name
        if current_status_id is not UNSET:
            field_dict["currentStatusId"] = current_status_id
        if total is not UNSET:
            field_dict["total"] = total
        if last_at is not UNSET:
            field_dict["lastAt"] = last_at
        if items is not UNSET:
            field_dict["items"] = items

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.lead_interaction_item_dto import LeadInteractionItemDto # noqa: PLC0415
        d = dict(src_dict)
        _contact_id = d.pop("contactId", UNSET)
        contact_id: UUID | Unset
        if isinstance(_contact_id,  Unset):
            contact_id = UNSET
        else:
            contact_id = UUID(_contact_id)




        def _parse_contact_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_code = _parse_contact_code(d.pop("contactCode", UNSET))


        def _parse_contact_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_name = _parse_contact_name(d.pop("contactName", UNSET))


        def _parse_current_status_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                current_status_id_type_0 = UUID(data)



                return current_status_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        current_status_id = _parse_current_status_id(d.pop("currentStatusId", UNSET))


        total = d.pop("total", UNSET)

        _last_at = d.pop("lastAt", UNSET)
        last_at: datetime.datetime | Unset
        if isinstance(_last_at,  Unset):
            last_at = UNSET
        else:
            last_at = datetime.datetime.fromisoformat(_last_at)




        def _parse_items(data: object) -> list[LeadInteractionItemDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                items_type_0 = []
                _items_type_0 = data
                for items_type_0_item_data in (_items_type_0):
                    items_type_0_item = LeadInteractionItemDto.from_dict(items_type_0_item_data)



                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[LeadInteractionItemDto] | None | Unset, data)

        items = _parse_items(d.pop("items", UNSET))


        lead_interaction_contact_dto = cls(
            contact_id=contact_id,
            contact_code=contact_code,
            contact_name=contact_name,
            current_status_id=current_status_id,
            total=total,
            last_at=last_at,
            items=items,
        )

        return lead_interaction_contact_dto

