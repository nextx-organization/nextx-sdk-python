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
  from ..models.fleet_terms import FleetTerms





T = TypeVar("T", bound="FleetDto")



@_attrs_define
class FleetDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    contact_id: UUID | Unset = UNSET
    """ Id khách hàng trong CRM """
    name: None | str | Unset = UNSET
    """ Tên """
    phone: None | str | Unset = UNSET
    """ Số điện thoại """
    terms: FleetTerms | Unset = UNSET
    vehicles: int | Unset = UNSET
    """ Số xe """
    debt: int | None | Unset = UNSET
    """ Nợ còn lại, VND """





    def to_dict(self) -> dict[str, Any]:
        from ..models.fleet_terms import FleetTerms # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        contact_id: str | Unset = UNSET
        if not isinstance(self.contact_id, Unset):
            contact_id = str(self.contact_id)

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        phone: None | str | Unset
        if isinstance(self.phone, Unset):
            phone = UNSET
        else:
            phone = self.phone

        terms: dict[str, Any] | Unset = UNSET
        if not isinstance(self.terms, Unset):
            terms = self.terms.to_dict()

        vehicles = self.vehicles

        debt: int | None | Unset
        if isinstance(self.debt, Unset):
            debt = UNSET
        else:
            debt = self.debt


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if contact_id is not UNSET:
            field_dict["contactId"] = contact_id
        if name is not UNSET:
            field_dict["name"] = name
        if phone is not UNSET:
            field_dict["phone"] = phone
        if terms is not UNSET:
            field_dict["terms"] = terms
        if vehicles is not UNSET:
            field_dict["vehicles"] = vehicles
        if debt is not UNSET:
            field_dict["debt"] = debt

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.fleet_terms import FleetTerms # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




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


        def _parse_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone = _parse_phone(d.pop("phone", UNSET))


        _terms = d.pop("terms", UNSET)
        terms: FleetTerms | Unset
        if isinstance(_terms,  Unset):
            terms = UNSET
        else:
            terms = FleetTerms.from_dict(_terms)




        vehicles = d.pop("vehicles", UNSET)

        def _parse_debt(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        debt = _parse_debt(d.pop("debt", UNSET))


        fleet_dto = cls(
            id=id,
            contact_id=contact_id,
            name=name,
            phone=phone,
            terms=terms,
            vehicles=vehicles,
            debt=debt,
        )

        return fleet_dto

