from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID






T = TypeVar("T", bound="ContractRelationDto")



@_attrs_define
class ContractRelationDto:
    

    kind: None | str
    """ Loại """
    contract_id: UUID
    """ Id hợp đồng """
    contract_code: None | str
    """ Mã hợp đồng """





    def to_dict(self) -> dict[str, Any]:
        kind: None | str
        kind = self.kind

        contract_id = str(self.contract_id)

        contract_code: None | str
        contract_code = self.contract_code


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "kind": kind,
            "contractId": contract_id,
            "contractCode": contract_code,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_kind(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        kind = _parse_kind(d.pop("kind"))


        contract_id = UUID(d.pop("contractId"))




        def _parse_contract_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        contract_code = _parse_contract_code(d.pop("contractCode"))


        contract_relation_dto = cls(
            kind=kind,
            contract_id=contract_id,
            contract_code=contract_code,
        )

        return contract_relation_dto

