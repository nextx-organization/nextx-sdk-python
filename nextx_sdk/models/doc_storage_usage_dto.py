from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="DocStorageUsageDto")



@_attrs_define
class DocStorageUsageDto:
    

    used_bytes: int | None | Unset = UNSET
    quota_bytes: int | None | Unset = UNSET
    used_percent: int | None | Unset = UNSET
    is_measured: bool | Unset = UNSET
    is_enforced: bool | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        used_bytes: int | None | Unset
        if isinstance(self.used_bytes, Unset):
            used_bytes = UNSET
        else:
            used_bytes = self.used_bytes

        quota_bytes: int | None | Unset
        if isinstance(self.quota_bytes, Unset):
            quota_bytes = UNSET
        else:
            quota_bytes = self.quota_bytes

        used_percent: int | None | Unset
        if isinstance(self.used_percent, Unset):
            used_percent = UNSET
        else:
            used_percent = self.used_percent

        is_measured = self.is_measured

        is_enforced = self.is_enforced


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if used_bytes is not UNSET:
            field_dict["usedBytes"] = used_bytes
        if quota_bytes is not UNSET:
            field_dict["quotaBytes"] = quota_bytes
        if used_percent is not UNSET:
            field_dict["usedPercent"] = used_percent
        if is_measured is not UNSET:
            field_dict["isMeasured"] = is_measured
        if is_enforced is not UNSET:
            field_dict["isEnforced"] = is_enforced

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_used_bytes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        used_bytes = _parse_used_bytes(d.pop("usedBytes", UNSET))


        def _parse_quota_bytes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        quota_bytes = _parse_quota_bytes(d.pop("quotaBytes", UNSET))


        def _parse_used_percent(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        used_percent = _parse_used_percent(d.pop("usedPercent", UNSET))


        is_measured = d.pop("isMeasured", UNSET)

        is_enforced = d.pop("isEnforced", UNSET)

        doc_storage_usage_dto = cls(
            used_bytes=used_bytes,
            quota_bytes=quota_bytes,
            used_percent=used_percent,
            is_measured=is_measured,
            is_enforced=is_enforced,
        )

        return doc_storage_usage_dto

