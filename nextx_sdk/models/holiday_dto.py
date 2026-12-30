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






T = TypeVar("T", bound="HolidayDto")



@_attrs_define
class HolidayDto:
    

    id: UUID
    """ Id bản ghi """
    date: datetime.date
    """ Ngày """
    name: None | str
    """ Tên """
    branch_id: None | Unset | UUID = UNSET
    """ Id chi nhánh """





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        date = self.date.isoformat()

        name: None | str
        name = self.name

        branch_id: None | str | Unset
        if isinstance(self.branch_id, Unset):
            branch_id = UNSET
        elif isinstance(self.branch_id, UUID):
            branch_id = str(self.branch_id)
        else:
            branch_id = self.branch_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "date": date,
            "name": name,
        })
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        date = datetime.date.fromisoformat(d.pop("date"))




        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        def _parse_branch_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                branch_id_type_0 = UUID(data)



                return branch_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        branch_id = _parse_branch_id(d.pop("branchId", UNSET))


        holiday_dto = cls(
            id=id,
            date=date,
            name=name,
            branch_id=branch_id,
        )

        return holiday_dto

