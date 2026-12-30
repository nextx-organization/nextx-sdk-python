from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="SubmitLeaveResult")



@_attrs_define
class SubmitLeaveResult:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    approval_flow: None | str | Unset = UNSET
    """ Quy trình duyệt """
    next_approver: None | str | Unset = UNSET
    """ Người duyệt kế tiếp """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        approval_flow: None | str | Unset
        if isinstance(self.approval_flow, Unset):
            approval_flow = UNSET
        else:
            approval_flow = self.approval_flow

        next_approver: None | str | Unset
        if isinstance(self.next_approver, Unset):
            next_approver = UNSET
        else:
            next_approver = self.next_approver


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if status is not UNSET:
            field_dict["status"] = status
        if approval_flow is not UNSET:
            field_dict["approvalFlow"] = approval_flow
        if next_approver is not UNSET:
            field_dict["nextApprover"] = next_approver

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




        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_approval_flow(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        approval_flow = _parse_approval_flow(d.pop("approvalFlow", UNSET))


        def _parse_next_approver(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_approver = _parse_next_approver(d.pop("nextApprover", UNSET))


        submit_leave_result = cls(
            id=id,
            status=status,
            approval_flow=approval_flow,
            next_approver=next_approver,
        )

        return submit_leave_result

