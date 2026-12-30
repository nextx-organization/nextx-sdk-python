from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ContractListTotalsDto")



@_attrs_define
class ContractListTotalsDto:
    

    total_contracts: int
    """ Tổng số hợp đồng """
    can_view_total: bool
    """ Khoá có được xem tổng tiền không; `false` thì các ô tiền là `null` """
    total_contract_value: float | None | Unset = UNSET
    """ Tổng giá trị hợp đồng, VND """
    total_paid: float | None | Unset = UNSET
    """ Tổng đã trả, VND """
    total_debt_remaining: float | None | Unset = UNSET
    """ Tổng còn nợ, VND """
    total_price_paid: float | None | Unset = UNSET
    """ Tổng giá bán sau giảm giá, VND """





    def to_dict(self) -> dict[str, Any]:
        total_contracts = self.total_contracts

        can_view_total = self.can_view_total

        total_contract_value: float | None | Unset
        if isinstance(self.total_contract_value, Unset):
            total_contract_value = UNSET
        else:
            total_contract_value = self.total_contract_value

        total_paid: float | None | Unset
        if isinstance(self.total_paid, Unset):
            total_paid = UNSET
        else:
            total_paid = self.total_paid

        total_debt_remaining: float | None | Unset
        if isinstance(self.total_debt_remaining, Unset):
            total_debt_remaining = UNSET
        else:
            total_debt_remaining = self.total_debt_remaining

        total_price_paid: float | None | Unset
        if isinstance(self.total_price_paid, Unset):
            total_price_paid = UNSET
        else:
            total_price_paid = self.total_price_paid


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "totalContracts": total_contracts,
            "canViewTotal": can_view_total,
        })
        if total_contract_value is not UNSET:
            field_dict["totalContractValue"] = total_contract_value
        if total_paid is not UNSET:
            field_dict["totalPaid"] = total_paid
        if total_debt_remaining is not UNSET:
            field_dict["totalDebtRemaining"] = total_debt_remaining
        if total_price_paid is not UNSET:
            field_dict["totalPricePaid"] = total_price_paid

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        total_contracts = d.pop("totalContracts")

        can_view_total = d.pop("canViewTotal")

        def _parse_total_contract_value(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        total_contract_value = _parse_total_contract_value(d.pop("totalContractValue", UNSET))


        def _parse_total_paid(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        total_paid = _parse_total_paid(d.pop("totalPaid", UNSET))


        def _parse_total_debt_remaining(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        total_debt_remaining = _parse_total_debt_remaining(d.pop("totalDebtRemaining", UNSET))


        def _parse_total_price_paid(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        total_price_paid = _parse_total_price_paid(d.pop("totalPricePaid", UNSET))


        contract_list_totals_dto = cls(
            total_contracts=total_contracts,
            can_view_total=can_view_total,
            total_contract_value=total_contract_value,
            total_paid=total_paid,
            total_debt_remaining=total_debt_remaining,
            total_price_paid=total_price_paid,
        )

        return contract_list_totals_dto

