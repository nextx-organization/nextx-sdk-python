from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="InvoiceInfo")



@_attrs_define
class InvoiceInfo:
    

    tax_code: None | str
    """ Mã số thuế """
    company_name: None | str
    """ Tên công ty """
    address: None | str
    """ Địa chỉ """
    email: None | str
    """ Địa chỉ email """
    buyer_name: None | str | Unset = UNSET
    """ Tên người mua """





    def to_dict(self) -> dict[str, Any]:
        tax_code: None | str
        tax_code = self.tax_code

        company_name: None | str
        company_name = self.company_name

        address: None | str
        address = self.address

        email: None | str
        email = self.email

        buyer_name: None | str | Unset
        if isinstance(self.buyer_name, Unset):
            buyer_name = UNSET
        else:
            buyer_name = self.buyer_name


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "taxCode": tax_code,
            "companyName": company_name,
            "address": address,
            "email": email,
        })
        if buyer_name is not UNSET:
            field_dict["buyerName"] = buyer_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_tax_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        tax_code = _parse_tax_code(d.pop("taxCode"))


        def _parse_company_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        company_name = _parse_company_name(d.pop("companyName"))


        def _parse_address(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        address = _parse_address(d.pop("address"))


        def _parse_email(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        email = _parse_email(d.pop("email"))


        def _parse_buyer_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        buyer_name = _parse_buyer_name(d.pop("buyerName", UNSET))


        invoice_info = cls(
            tax_code=tax_code,
            company_name=company_name,
            address=address,
            email=email,
            buyer_name=buyer_name,
        )

        return invoice_info

