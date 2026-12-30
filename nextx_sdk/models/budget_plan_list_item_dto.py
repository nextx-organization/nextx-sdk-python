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






T = TypeVar("T", bound="BudgetPlanListItemDto")



@_attrs_define
class BudgetPlanListItemDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    legal_entity_id: None | Unset | UUID = UNSET
    """ Id pháp nhân """
    year: int | Unset = UNSET
    """ Năm """
    name: None | str | Unset = UNSET
    """ Tên """
    version_no: int | Unset = UNSET
    """ Số phiên bản """
    based_on_plan_id: None | Unset | UUID = UNSET
    """ Id kế hoạch làm gốc """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    basis: None | str | Unset = UNSET
    """ Cách tính định mức: `FIXED` cố định, `PERCENT` theo tỷ lệ, `FILL` bù cho đủ """
    note: None | str | Unset = UNSET
    """ Ghi chú """
    approved_by: None | Unset | UUID = UNSET
    """ Id người duyệt """
    approved_at: datetime.datetime | None | Unset = UNSET
    """ Duyệt lúc """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        legal_entity_id: None | str | Unset
        if isinstance(self.legal_entity_id, Unset):
            legal_entity_id = UNSET
        elif isinstance(self.legal_entity_id, UUID):
            legal_entity_id = str(self.legal_entity_id)
        else:
            legal_entity_id = self.legal_entity_id

        year = self.year

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        version_no = self.version_no

        based_on_plan_id: None | str | Unset
        if isinstance(self.based_on_plan_id, Unset):
            based_on_plan_id = UNSET
        elif isinstance(self.based_on_plan_id, UUID):
            based_on_plan_id = str(self.based_on_plan_id)
        else:
            based_on_plan_id = self.based_on_plan_id

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        basis: None | str | Unset
        if isinstance(self.basis, Unset):
            basis = UNSET
        else:
            basis = self.basis

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        approved_by: None | str | Unset
        if isinstance(self.approved_by, Unset):
            approved_by = UNSET
        elif isinstance(self.approved_by, UUID):
            approved_by = str(self.approved_by)
        else:
            approved_by = self.approved_by

        approved_at: None | str | Unset
        if isinstance(self.approved_at, Unset):
            approved_at = UNSET
        elif isinstance(self.approved_at, datetime.datetime):
            approved_at = self.approved_at.isoformat()
        else:
            approved_at = self.approved_at


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if legal_entity_id is not UNSET:
            field_dict["legalEntityId"] = legal_entity_id
        if year is not UNSET:
            field_dict["year"] = year
        if name is not UNSET:
            field_dict["name"] = name
        if version_no is not UNSET:
            field_dict["versionNo"] = version_no
        if based_on_plan_id is not UNSET:
            field_dict["basedOnPlanId"] = based_on_plan_id
        if status is not UNSET:
            field_dict["status"] = status
        if basis is not UNSET:
            field_dict["basis"] = basis
        if note is not UNSET:
            field_dict["note"] = note
        if approved_by is not UNSET:
            field_dict["approvedBy"] = approved_by
        if approved_at is not UNSET:
            field_dict["approvedAt"] = approved_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_legal_entity_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                legal_entity_id_type_0 = UUID(data)



                return legal_entity_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        legal_entity_id = _parse_legal_entity_id(d.pop("legalEntityId", UNSET))


        year = d.pop("year", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        version_no = d.pop("versionNo", UNSET)

        def _parse_based_on_plan_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                based_on_plan_id_type_0 = UUID(data)



                return based_on_plan_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        based_on_plan_id = _parse_based_on_plan_id(d.pop("basedOnPlanId", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_basis(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        basis = _parse_basis(d.pop("basis", UNSET))


        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        def _parse_approved_by(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                approved_by_type_0 = UUID(data)



                return approved_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        approved_by = _parse_approved_by(d.pop("approvedBy", UNSET))


        def _parse_approved_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                approved_at_type_0 = datetime.datetime.fromisoformat(data)



                return approved_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        approved_at = _parse_approved_at(d.pop("approvedAt", UNSET))


        budget_plan_list_item_dto = cls(
            id=id,
            legal_entity_id=legal_entity_id,
            year=year,
            name=name,
            version_no=version_no,
            based_on_plan_id=based_on_plan_id,
            status=status,
            basis=basis,
            note=note,
            approved_by=approved_by,
            approved_at=approved_at,
        )

        return budget_plan_list_item_dto

