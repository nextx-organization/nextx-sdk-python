from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="StayAccountingDto")



@_attrs_define
class StayAccountingDto:
    

    invoice_when_owing: bool | Unset = UNSET
    cancel_fee_product_id: None | Unset | UUID = UNSET





    def to_dict(self) -> dict[str, Any]:
        invoice_when_owing = self.invoice_when_owing

        cancel_fee_product_id: None | str | Unset
        if isinstance(self.cancel_fee_product_id, Unset):
            cancel_fee_product_id = UNSET
        elif isinstance(self.cancel_fee_product_id, UUID):
            cancel_fee_product_id = str(self.cancel_fee_product_id)
        else:
            cancel_fee_product_id = self.cancel_fee_product_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if invoice_when_owing is not UNSET:
            field_dict["invoiceWhenOwing"] = invoice_when_owing
        if cancel_fee_product_id is not UNSET:
            field_dict["cancelFeeProductId"] = cancel_fee_product_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        invoice_when_owing = d.pop("invoiceWhenOwing", UNSET)

        def _parse_cancel_fee_product_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                cancel_fee_product_id_type_0 = UUID(data)



                return cancel_fee_product_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        cancel_fee_product_id = _parse_cancel_fee_product_id(d.pop("cancelFeeProductId", UNSET))


        stay_accounting_dto = cls(
            invoice_when_owing=invoice_when_owing,
            cancel_fee_product_id=cancel_fee_product_id,
        )

        return stay_accounting_dto

