from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="UpdateProviderSignersResult")



@_attrs_define
class UpdateProviderSignersResult:
    

    updated_count: int | Unset = UNSET
    """ Số bản ghi đã cập nhật """
    provider_status_name: None | str | Unset = UNSET
    """ Trạng thái bên nhà cung cấp """





    def to_dict(self) -> dict[str, Any]:
        updated_count = self.updated_count

        provider_status_name: None | str | Unset
        if isinstance(self.provider_status_name, Unset):
            provider_status_name = UNSET
        else:
            provider_status_name = self.provider_status_name


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if updated_count is not UNSET:
            field_dict["updatedCount"] = updated_count
        if provider_status_name is not UNSET:
            field_dict["providerStatusName"] = provider_status_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        updated_count = d.pop("updatedCount", UNSET)

        def _parse_provider_status_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        provider_status_name = _parse_provider_status_name(d.pop("providerStatusName", UNSET))


        update_provider_signers_result = cls(
            updated_count=updated_count,
            provider_status_name=provider_status_name,
        )

        return update_provider_signers_result

