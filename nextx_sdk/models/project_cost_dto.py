from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.project_cost_dto_kind import check_project_cost_dto_kind
from ..models.project_cost_dto_kind import ProjectCostDtoKind
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="ProjectCostDto")



@_attrs_define
class ProjectCostDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    item_id: None | Unset | UUID = UNSET
    """ Id hạng mục dự án, `null` là chi phí chung """
    kind: ProjectCostDtoKind | Unset = UNSET
    """ Loại chi phí """
    spent_on: datetime.date | Unset = UNSET
    """ Ngày chi """
    amount: float | Unset = UNSET
    """ Số tiền, VND """
    note: None | str | Unset = UNSET
    """ Ghi chú """
    created_by: None | Unset | UUID = UNSET
    """ Id người tạo """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        item_id: None | str | Unset
        if isinstance(self.item_id, Unset):
            item_id = UNSET
        elif isinstance(self.item_id, UUID):
            item_id = str(self.item_id)
        else:
            item_id = self.item_id

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind


        spent_on: str | Unset = UNSET
        if not isinstance(self.spent_on, Unset):
            spent_on = self.spent_on.isoformat()

        amount = self.amount

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        created_by: None | str | Unset
        if isinstance(self.created_by, Unset):
            created_by = UNSET
        elif isinstance(self.created_by, UUID):
            created_by = str(self.created_by)
        else:
            created_by = self.created_by

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if item_id is not UNSET:
            field_dict["itemId"] = item_id
        if kind is not UNSET:
            field_dict["kind"] = kind
        if spent_on is not UNSET:
            field_dict["spentOn"] = spent_on
        if amount is not UNSET:
            field_dict["amount"] = amount
        if note is not UNSET:
            field_dict["note"] = note
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at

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




        def _parse_item_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                item_id_type_0 = UUID(data)



                return item_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        item_id = _parse_item_id(d.pop("itemId", UNSET))


        _kind = d.pop("kind", UNSET)
        kind: ProjectCostDtoKind | Unset
        if isinstance(_kind,  Unset):
            kind = UNSET
        else:
            kind = check_project_cost_dto_kind(_kind)




        _spent_on = d.pop("spentOn", UNSET)
        spent_on: datetime.date | Unset
        if isinstance(_spent_on,  Unset):
            spent_on = UNSET
        else:
            spent_on = datetime.date.fromisoformat(_spent_on)




        amount = d.pop("amount", UNSET)

        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        def _parse_created_by(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_by_type_0 = UUID(data)



                return created_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        created_by = _parse_created_by(d.pop("createdBy", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        project_cost_dto = cls(
            id=id,
            item_id=item_id,
            kind=kind,
            spent_on=spent_on,
            amount=amount,
            note=note,
            created_by=created_by,
            created_at=created_at,
        )

        return project_cost_dto

