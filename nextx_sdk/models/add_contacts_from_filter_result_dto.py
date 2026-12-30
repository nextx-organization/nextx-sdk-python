from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="AddContactsFromFilterResultDto")



@_attrs_define
class AddContactsFromFilterResultDto:
    

    added: int | Unset = UNSET
    """ Số bản ghi đã thêm """
    already_in: int | Unset = UNSET
    """ Số khách đã có sẵn trong chiến dịch """
    skipped: int | Unset = UNSET
    """ Số bản ghi bỏ qua """





    def to_dict(self) -> dict[str, Any]:
        added = self.added

        already_in = self.already_in

        skipped = self.skipped


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if added is not UNSET:
            field_dict["added"] = added
        if already_in is not UNSET:
            field_dict["alreadyIn"] = already_in
        if skipped is not UNSET:
            field_dict["skipped"] = skipped

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        added = d.pop("added", UNSET)

        already_in = d.pop("alreadyIn", UNSET)

        skipped = d.pop("skipped", UNSET)

        add_contacts_from_filter_result_dto = cls(
            added=added,
            already_in=already_in,
            skipped=skipped,
        )

        return add_contacts_from_filter_result_dto

