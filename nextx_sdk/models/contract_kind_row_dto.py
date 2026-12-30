from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="ContractKindRowDto")



@_attrs_define
class ContractKindRowDto:
    

    kind: None | str
    """ Loại """
    contract_count: int
    """ Số hợp đồng """
    percent: float
    """ Tỷ lệ, % """





    def to_dict(self) -> dict[str, Any]:
        kind: None | str
        kind = self.kind

        contract_count = self.contract_count

        percent = self.percent


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "kind": kind,
            "contractCount": contract_count,
            "percent": percent,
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


        contract_count = d.pop("contractCount")

        percent = d.pop("percent")

        contract_kind_row_dto = cls(
            kind=kind,
            contract_count=contract_count,
            percent=percent,
        )

        return contract_kind_row_dto

