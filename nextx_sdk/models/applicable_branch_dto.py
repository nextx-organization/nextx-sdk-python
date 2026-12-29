from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID






T = TypeVar("T", bound="ApplicableBranchDto")



@_attrs_define
class ApplicableBranchDto:
    

    branch_id: UUID
    """ Id chi nhánh """
    branch_name: None | str
    """ Tên chi nhánh """





    def to_dict(self) -> dict[str, Any]:
        branch_id = str(self.branch_id)

        branch_name: None | str
        branch_name = self.branch_name


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "branchId": branch_id,
            "branchName": branch_name,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        branch_id = UUID(d.pop("branchId"))




        def _parse_branch_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        branch_name = _parse_branch_name(d.pop("branchName"))


        applicable_branch_dto = cls(
            branch_id=branch_id,
            branch_name=branch_name,
        )

        return applicable_branch_dto

