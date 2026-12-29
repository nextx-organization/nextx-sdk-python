from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="ContractCancelWalletPreviewDto")



@_attrs_define
class ContractCancelWalletPreviewDto:
    

    contract_code: None | str
    """ Mã hợp đồng """
    contract_value: float
    used_value: float
    """ Giá trị đã dùng, VND """
    basis: None | str
    """ Cách tính định mức: `FIXED` cố định, `PERCENT` theo tỷ lệ, `FILL` bù cho đủ """
    used_sessions: int
    """ Số buổi đã dùng """
    total_sessions: int
    """ Tổng số buổi """
    used_days: int
    total_days: int
    """ Tổng số ngày """
    paid: float
    """ Đã trả, VND """
    wallet_credit: float
    wallet_balance: float
    wallet_balance_after: float
    wallet_enabled: bool





    def to_dict(self) -> dict[str, Any]:
        contract_code: None | str
        contract_code = self.contract_code

        contract_value = self.contract_value

        used_value = self.used_value

        basis: None | str
        basis = self.basis

        used_sessions = self.used_sessions

        total_sessions = self.total_sessions

        used_days = self.used_days

        total_days = self.total_days

        paid = self.paid

        wallet_credit = self.wallet_credit

        wallet_balance = self.wallet_balance

        wallet_balance_after = self.wallet_balance_after

        wallet_enabled = self.wallet_enabled


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "contractCode": contract_code,
            "contractValue": contract_value,
            "usedValue": used_value,
            "basis": basis,
            "usedSessions": used_sessions,
            "totalSessions": total_sessions,
            "usedDays": used_days,
            "totalDays": total_days,
            "paid": paid,
            "walletCredit": wallet_credit,
            "walletBalance": wallet_balance,
            "walletBalanceAfter": wallet_balance_after,
            "walletEnabled": wallet_enabled,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_contract_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        contract_code = _parse_contract_code(d.pop("contractCode"))


        contract_value = d.pop("contractValue")

        used_value = d.pop("usedValue")

        def _parse_basis(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        basis = _parse_basis(d.pop("basis"))


        used_sessions = d.pop("usedSessions")

        total_sessions = d.pop("totalSessions")

        used_days = d.pop("usedDays")

        total_days = d.pop("totalDays")

        paid = d.pop("paid")

        wallet_credit = d.pop("walletCredit")

        wallet_balance = d.pop("walletBalance")

        wallet_balance_after = d.pop("walletBalanceAfter")

        wallet_enabled = d.pop("walletEnabled")

        contract_cancel_wallet_preview_dto = cls(
            contract_code=contract_code,
            contract_value=contract_value,
            used_value=used_value,
            basis=basis,
            used_sessions=used_sessions,
            total_sessions=total_sessions,
            used_days=used_days,
            total_days=total_days,
            paid=paid,
            wallet_credit=wallet_credit,
            wallet_balance=wallet_balance,
            wallet_balance_after=wallet_balance_after,
            wallet_enabled=wallet_enabled,
        )

        return contract_cancel_wallet_preview_dto

