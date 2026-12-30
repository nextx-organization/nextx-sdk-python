from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="ContractRemainingValueDto")



@_attrs_define
class ContractRemainingValueDto:
    

    contract_code: None | str
    """ Mã hợp đồng """
    package_name: None | str
    """ Tên gói """
    paid_cash: float
    credit_received: float
    paid_base: float
    contract_value: float
    used_value: float
    """ Giá trị đã dùng, VND """
    remaining_value: float
    """ Giá trị còn lại, VND """
    old_debt: float
    carried_debt: float
    """ Nợ chuyển từ hợp đồng cũ, VND """
    basis: None | str
    """ Cách tính định mức: `FIXED` cố định, `PERCENT` theo tỷ lệ, `FILL` bù cho đủ """
    remaining_days: int
    """ Số ngày còn lại """
    total_days: int
    """ Tổng số ngày """
    remaining_sessions: int
    """ Số buổi còn lại """
    total_sessions: int
    """ Tổng số buổi """





    def to_dict(self) -> dict[str, Any]:
        contract_code: None | str
        contract_code = self.contract_code

        package_name: None | str
        package_name = self.package_name

        paid_cash = self.paid_cash

        credit_received = self.credit_received

        paid_base = self.paid_base

        contract_value = self.contract_value

        used_value = self.used_value

        remaining_value = self.remaining_value

        old_debt = self.old_debt

        carried_debt = self.carried_debt

        basis: None | str
        basis = self.basis

        remaining_days = self.remaining_days

        total_days = self.total_days

        remaining_sessions = self.remaining_sessions

        total_sessions = self.total_sessions


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "contractCode": contract_code,
            "packageName": package_name,
            "paidCash": paid_cash,
            "creditReceived": credit_received,
            "paidBase": paid_base,
            "contractValue": contract_value,
            "usedValue": used_value,
            "remainingValue": remaining_value,
            "oldDebt": old_debt,
            "carriedDebt": carried_debt,
            "basis": basis,
            "remainingDays": remaining_days,
            "totalDays": total_days,
            "remainingSessions": remaining_sessions,
            "totalSessions": total_sessions,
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


        def _parse_package_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        package_name = _parse_package_name(d.pop("packageName"))


        paid_cash = d.pop("paidCash")

        credit_received = d.pop("creditReceived")

        paid_base = d.pop("paidBase")

        contract_value = d.pop("contractValue")

        used_value = d.pop("usedValue")

        remaining_value = d.pop("remainingValue")

        old_debt = d.pop("oldDebt")

        carried_debt = d.pop("carriedDebt")

        def _parse_basis(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        basis = _parse_basis(d.pop("basis"))


        remaining_days = d.pop("remainingDays")

        total_days = d.pop("totalDays")

        remaining_sessions = d.pop("remainingSessions")

        total_sessions = d.pop("totalSessions")

        contract_remaining_value_dto = cls(
            contract_code=contract_code,
            package_name=package_name,
            paid_cash=paid_cash,
            credit_received=credit_received,
            paid_base=paid_base,
            contract_value=contract_value,
            used_value=used_value,
            remaining_value=remaining_value,
            old_debt=old_debt,
            carried_debt=carried_debt,
            basis=basis,
            remaining_days=remaining_days,
            total_days=total_days,
            remaining_sessions=remaining_sessions,
            total_sessions=total_sessions,
        )

        return contract_remaining_value_dto

