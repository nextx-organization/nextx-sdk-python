from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="AddSignersToContractResult")



@_attrs_define
class AddSignersToContractResult:
    

    signers_added: int | Unset = UNSET
    """ Số người ký đã thêm """
    signers_skipped: int | Unset = UNSET
    """ Số người ký bỏ qua """





    def to_dict(self) -> dict[str, Any]:
        signers_added = self.signers_added

        signers_skipped = self.signers_skipped


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if signers_added is not UNSET:
            field_dict["signersAdded"] = signers_added
        if signers_skipped is not UNSET:
            field_dict["signersSkipped"] = signers_skipped

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        signers_added = d.pop("signersAdded", UNSET)

        signers_skipped = d.pop("signersSkipped", UNSET)

        add_signers_to_contract_result = cls(
            signers_added=signers_added,
            signers_skipped=signers_skipped,
        )

        return add_signers_to_contract_result

