from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="CreateContractResult")



@_attrs_define
class CreateContractResult:
    

    contract_id: UUID | Unset = UNSET
    """ Id hợp đồng """
    contract_number: None | str | Unset = UNSET
    """ Số hợp đồng """





    def to_dict(self) -> dict[str, Any]:
        contract_id: str | Unset = UNSET
        if not isinstance(self.contract_id, Unset):
            contract_id = str(self.contract_id)

        contract_number: None | str | Unset
        if isinstance(self.contract_number, Unset):
            contract_number = UNSET
        else:
            contract_number = self.contract_number


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if contract_id is not UNSET:
            field_dict["contractId"] = contract_id
        if contract_number is not UNSET:
            field_dict["contractNumber"] = contract_number

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _contract_id = d.pop("contractId", UNSET)
        contract_id: UUID | Unset
        if isinstance(_contract_id,  Unset):
            contract_id = UNSET
        else:
            contract_id = UUID(_contract_id)




        def _parse_contract_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contract_number = _parse_contract_number(d.pop("contractNumber", UNSET))


        create_contract_result = cls(
            contract_id=contract_id,
            contract_number=contract_number,
        )

        return create_contract_result

