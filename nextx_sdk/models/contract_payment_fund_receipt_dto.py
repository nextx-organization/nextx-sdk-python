from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="ContractPaymentFundReceiptDto")



@_attrs_define
class ContractPaymentFundReceiptDto:
    

    id: UUID
    """ Id bản ghi """
    code: None | str
    """ Mã """
    amount: int
    """ Số tiền, VND """
    status: None | str
    """ Trạng thái """
    payment_method: None | str | Unset = UNSET
    """ Cách thanh toán """
    fund_account_name: None | str | Unset = UNSET
    """ Tên quỹ """





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        code: None | str
        code = self.code

        amount = self.amount

        status: None | str
        status = self.status

        payment_method: None | str | Unset
        if isinstance(self.payment_method, Unset):
            payment_method = UNSET
        else:
            payment_method = self.payment_method

        fund_account_name: None | str | Unset
        if isinstance(self.fund_account_name, Unset):
            fund_account_name = UNSET
        else:
            fund_account_name = self.fund_account_name


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "code": code,
            "amount": amount,
            "status": status,
        })
        if payment_method is not UNSET:
            field_dict["paymentMethod"] = payment_method
        if fund_account_name is not UNSET:
            field_dict["fundAccountName"] = fund_account_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        def _parse_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        code = _parse_code(d.pop("code"))


        amount = d.pop("amount")

        def _parse_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status = _parse_status(d.pop("status"))


        def _parse_payment_method(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payment_method = _parse_payment_method(d.pop("paymentMethod", UNSET))


        def _parse_fund_account_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fund_account_name = _parse_fund_account_name(d.pop("fundAccountName", UNSET))


        contract_payment_fund_receipt_dto = cls(
            id=id,
            code=code,
            amount=amount,
            status=status,
            payment_method=payment_method,
            fund_account_name=fund_account_name,
        )

        return contract_payment_fund_receipt_dto

