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






T = TypeVar("T", bound="ColdCustomerDto")



@_attrs_define
class ColdCustomerDto:
    

    contact_id: UUID | Unset = UNSET
    """ Id khách hàng trong CRM """
    name: None | str | Unset = UNSET
    """ Tên """
    code: None | str | Unset = UNSET
    """ Mã """
    last_paid_on: datetime.date | Unset = UNSET
    days_since: int | Unset = UNSET
    spent: float | Unset = UNSET
    owner_id: None | Unset | UUID = UNSET
    """ Id người phụ trách """
    last_touch_at: datetime.datetime | None | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        contact_id: str | Unset = UNSET
        if not isinstance(self.contact_id, Unset):
            contact_id = str(self.contact_id)

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        last_paid_on: str | Unset = UNSET
        if not isinstance(self.last_paid_on, Unset):
            last_paid_on = self.last_paid_on.isoformat()

        days_since = self.days_since

        spent = self.spent

        owner_id: None | str | Unset
        if isinstance(self.owner_id, Unset):
            owner_id = UNSET
        elif isinstance(self.owner_id, UUID):
            owner_id = str(self.owner_id)
        else:
            owner_id = self.owner_id

        last_touch_at: None | str | Unset
        if isinstance(self.last_touch_at, Unset):
            last_touch_at = UNSET
        elif isinstance(self.last_touch_at, datetime.datetime):
            last_touch_at = self.last_touch_at.isoformat()
        else:
            last_touch_at = self.last_touch_at


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if contact_id is not UNSET:
            field_dict["contactId"] = contact_id
        if name is not UNSET:
            field_dict["name"] = name
        if code is not UNSET:
            field_dict["code"] = code
        if last_paid_on is not UNSET:
            field_dict["lastPaidOn"] = last_paid_on
        if days_since is not UNSET:
            field_dict["daysSince"] = days_since
        if spent is not UNSET:
            field_dict["spent"] = spent
        if owner_id is not UNSET:
            field_dict["ownerId"] = owner_id
        if last_touch_at is not UNSET:
            field_dict["lastTouchAt"] = last_touch_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _contact_id = d.pop("contactId", UNSET)
        contact_id: UUID | Unset
        if isinstance(_contact_id,  Unset):
            contact_id = UNSET
        else:
            contact_id = UUID(_contact_id)




        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        _last_paid_on = d.pop("lastPaidOn", UNSET)
        last_paid_on: datetime.date | Unset
        if isinstance(_last_paid_on,  Unset):
            last_paid_on = UNSET
        else:
            last_paid_on = datetime.date.fromisoformat(_last_paid_on)




        days_since = d.pop("daysSince", UNSET)

        spent = d.pop("spent", UNSET)

        def _parse_owner_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                owner_id_type_0 = UUID(data)



                return owner_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        owner_id = _parse_owner_id(d.pop("ownerId", UNSET))


        def _parse_last_touch_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_touch_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_touch_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_touch_at = _parse_last_touch_at(d.pop("lastTouchAt", UNSET))


        cold_customer_dto = cls(
            contact_id=contact_id,
            name=name,
            code=code,
            last_paid_on=last_paid_on,
            days_since=days_since,
            spent=spent,
            owner_id=owner_id,
            last_touch_at=last_touch_at,
        )

        return cold_customer_dto

