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






T = TypeVar("T", bound="IntegrationCheckinDto")



@_attrs_define
class IntegrationCheckinDto:
    

    id: UUID
    """ Id bản ghi """
    member_id: UUID
    """ Id hội viên """
    checkin_type: None | str
    """ Loại lượt vào, ví dụ `PT` """
    checkin_at: datetime.datetime
    """ Thời điểm ghé """
    is_valid: bool
    """ Lượt hợp lệ """
    access_decision: None | str
    """ Kết quả cho vào """
    member_code: None | str | Unset = UNSET
    """ Mã hội viên """
    branch_id: None | Unset | UUID = UNSET
    """ Id chi nhánh """
    branch_code: None | str | Unset = UNSET
    """ Mã chi nhánh """
    checkout_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm rời """





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        member_id = str(self.member_id)

        checkin_type: None | str
        checkin_type = self.checkin_type

        checkin_at = self.checkin_at.isoformat()

        is_valid = self.is_valid

        access_decision: None | str
        access_decision = self.access_decision

        member_code: None | str | Unset
        if isinstance(self.member_code, Unset):
            member_code = UNSET
        else:
            member_code = self.member_code

        branch_id: None | str | Unset
        if isinstance(self.branch_id, Unset):
            branch_id = UNSET
        elif isinstance(self.branch_id, UUID):
            branch_id = str(self.branch_id)
        else:
            branch_id = self.branch_id

        branch_code: None | str | Unset
        if isinstance(self.branch_code, Unset):
            branch_code = UNSET
        else:
            branch_code = self.branch_code

        checkout_at: None | str | Unset
        if isinstance(self.checkout_at, Unset):
            checkout_at = UNSET
        elif isinstance(self.checkout_at, datetime.datetime):
            checkout_at = self.checkout_at.isoformat()
        else:
            checkout_at = self.checkout_at


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "memberId": member_id,
            "checkinType": checkin_type,
            "checkinAt": checkin_at,
            "isValid": is_valid,
            "accessDecision": access_decision,
        })
        if member_code is not UNSET:
            field_dict["memberCode"] = member_code
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if branch_code is not UNSET:
            field_dict["branchCode"] = branch_code
        if checkout_at is not UNSET:
            field_dict["checkoutAt"] = checkout_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        member_id = UUID(d.pop("memberId"))




        def _parse_checkin_type(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        checkin_type = _parse_checkin_type(d.pop("checkinType"))


        checkin_at = datetime.datetime.fromisoformat(d.pop("checkinAt"))




        is_valid = d.pop("isValid")

        def _parse_access_decision(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        access_decision = _parse_access_decision(d.pop("accessDecision"))


        def _parse_member_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        member_code = _parse_member_code(d.pop("memberCode", UNSET))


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


        def _parse_branch_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        branch_code = _parse_branch_code(d.pop("branchCode", UNSET))


        def _parse_checkout_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                checkout_at_type_0 = datetime.datetime.fromisoformat(data)



                return checkout_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        checkout_at = _parse_checkout_at(d.pop("checkoutAt", UNSET))


        integration_checkin_dto = cls(
            id=id,
            member_id=member_id,
            checkin_type=checkin_type,
            checkin_at=checkin_at,
            is_valid=is_valid,
            access_decision=access_decision,
            member_code=member_code,
            branch_id=branch_id,
            branch_code=branch_code,
            checkout_at=checkout_at,
        )

        return integration_checkin_dto

