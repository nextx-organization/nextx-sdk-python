from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.loyalty_member_dto import LoyaltyMemberDto
  from ..models.loyalty_transaction_dto import LoyaltyTransactionDto





T = TypeVar("T", bound="LoyaltyMemberDetailDto")



@_attrs_define
class LoyaltyMemberDetailDto:
    

    member: LoyaltyMemberDto | Unset = UNSET
    recent_transactions: list[LoyaltyTransactionDto] | None | Unset = UNSET
    """ 20 giao dịch điểm gần nhất """





    def to_dict(self) -> dict[str, Any]:
        from ..models.loyalty_member_dto import LoyaltyMemberDto # noqa: PLC0415
        from ..models.loyalty_transaction_dto import LoyaltyTransactionDto # noqa: PLC0415
        member: dict[str, Any] | Unset = UNSET
        if not isinstance(self.member, Unset):
            member = self.member.to_dict()

        recent_transactions: list[dict[str, Any]] | None | Unset
        if isinstance(self.recent_transactions, Unset):
            recent_transactions = UNSET
        elif isinstance(self.recent_transactions, list):
            recent_transactions = []
            for recent_transactions_type_0_item_data in self.recent_transactions:
                recent_transactions_type_0_item = recent_transactions_type_0_item_data.to_dict()
                recent_transactions.append(recent_transactions_type_0_item)


        else:
            recent_transactions = self.recent_transactions


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if member is not UNSET:
            field_dict["member"] = member
        if recent_transactions is not UNSET:
            field_dict["recentTransactions"] = recent_transactions

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.loyalty_member_dto import LoyaltyMemberDto # noqa: PLC0415
        from ..models.loyalty_transaction_dto import LoyaltyTransactionDto # noqa: PLC0415
        d = dict(src_dict)
        _member = d.pop("member", UNSET)
        member: LoyaltyMemberDto | Unset
        if isinstance(_member,  Unset):
            member = UNSET
        else:
            member = LoyaltyMemberDto.from_dict(_member)




        def _parse_recent_transactions(data: object) -> list[LoyaltyTransactionDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                recent_transactions_type_0 = []
                _recent_transactions_type_0 = data
                for recent_transactions_type_0_item_data in (_recent_transactions_type_0):
                    recent_transactions_type_0_item = LoyaltyTransactionDto.from_dict(recent_transactions_type_0_item_data)



                    recent_transactions_type_0.append(recent_transactions_type_0_item)

                return recent_transactions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[LoyaltyTransactionDto] | None | Unset, data)

        recent_transactions = _parse_recent_transactions(d.pop("recentTransactions", UNSET))


        loyalty_member_detail_dto = cls(
            member=member,
            recent_transactions=recent_transactions,
        )

        return loyalty_member_detail_dto

