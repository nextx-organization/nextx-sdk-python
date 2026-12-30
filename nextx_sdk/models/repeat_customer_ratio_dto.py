from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="RepeatCustomerRatioDto")



@_attrs_define
class RepeatCustomerRatioDto:
    

    total_members: int
    """ Tổng số hội viên """
    members_with_contract: int
    """ Số hội viên có hợp đồng """
    members_with_two_plus: int
    """ Số hội viên có từ hai hợp đồng """
    percent_of_total: float
    """ Tỷ lệ trên tổng số hội viên, % """
    percent_of_with_contract: float
    """ Tỷ lệ trên số hội viên có hợp đồng, % """





    def to_dict(self) -> dict[str, Any]:
        total_members = self.total_members

        members_with_contract = self.members_with_contract

        members_with_two_plus = self.members_with_two_plus

        percent_of_total = self.percent_of_total

        percent_of_with_contract = self.percent_of_with_contract


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "totalMembers": total_members,
            "membersWithContract": members_with_contract,
            "membersWithTwoPlus": members_with_two_plus,
            "percentOfTotal": percent_of_total,
            "percentOfWithContract": percent_of_with_contract,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        total_members = d.pop("totalMembers")

        members_with_contract = d.pop("membersWithContract")

        members_with_two_plus = d.pop("membersWithTwoPlus")

        percent_of_total = d.pop("percentOfTotal")

        percent_of_with_contract = d.pop("percentOfWithContract")

        repeat_customer_ratio_dto = cls(
            total_members=total_members,
            members_with_contract=members_with_contract,
            members_with_two_plus=members_with_two_plus,
            percent_of_total=percent_of_total,
            percent_of_with_contract=percent_of_with_contract,
        )

        return repeat_customer_ratio_dto

