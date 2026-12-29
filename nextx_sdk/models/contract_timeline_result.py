from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.contract_timeline_entry_dto import ContractTimelineEntryDto





T = TypeVar("T", bound="ContractTimelineResult")



@_attrs_define
class ContractTimelineResult:
    

    contract_id: UUID | Unset = UNSET
    """ Id hợp đồng """
    provider_history_included: bool | Unset = UNSET
    """ Đã gồm lịch sử bên nhà cung cấp """
    provider_history_error: None | str | Unset = UNSET
    """ Lỗi khi lấy lịch sử từ nhà cung cấp """
    provider_fetched_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm lấy từ nhà cung cấp """
    provider_from_cache: bool | Unset = UNSET
    """ Dữ liệu nhà cung cấp lấy từ bản lưu tạm """
    entries: list[ContractTimelineEntryDto] | None | Unset = UNSET
    """ Các mục """





    def to_dict(self) -> dict[str, Any]:
        from ..models.contract_timeline_entry_dto import ContractTimelineEntryDto # noqa: PLC0415
        contract_id: str | Unset = UNSET
        if not isinstance(self.contract_id, Unset):
            contract_id = str(self.contract_id)

        provider_history_included = self.provider_history_included

        provider_history_error: None | str | Unset
        if isinstance(self.provider_history_error, Unset):
            provider_history_error = UNSET
        else:
            provider_history_error = self.provider_history_error

        provider_fetched_at: None | str | Unset
        if isinstance(self.provider_fetched_at, Unset):
            provider_fetched_at = UNSET
        elif isinstance(self.provider_fetched_at, datetime.datetime):
            provider_fetched_at = self.provider_fetched_at.isoformat()
        else:
            provider_fetched_at = self.provider_fetched_at

        provider_from_cache = self.provider_from_cache

        entries: list[dict[str, Any]] | None | Unset
        if isinstance(self.entries, Unset):
            entries = UNSET
        elif isinstance(self.entries, list):
            entries = []
            for entries_type_0_item_data in self.entries:
                entries_type_0_item = entries_type_0_item_data.to_dict()
                entries.append(entries_type_0_item)


        else:
            entries = self.entries


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if contract_id is not UNSET:
            field_dict["contractId"] = contract_id
        if provider_history_included is not UNSET:
            field_dict["providerHistoryIncluded"] = provider_history_included
        if provider_history_error is not UNSET:
            field_dict["providerHistoryError"] = provider_history_error
        if provider_fetched_at is not UNSET:
            field_dict["providerFetchedAt"] = provider_fetched_at
        if provider_from_cache is not UNSET:
            field_dict["providerFromCache"] = provider_from_cache
        if entries is not UNSET:
            field_dict["entries"] = entries

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.contract_timeline_entry_dto import ContractTimelineEntryDto # noqa: PLC0415
        d = dict(src_dict)
        _contract_id = d.pop("contractId", UNSET)
        contract_id: UUID | Unset
        if isinstance(_contract_id,  Unset):
            contract_id = UNSET
        else:
            contract_id = UUID(_contract_id)




        provider_history_included = d.pop("providerHistoryIncluded", UNSET)

        def _parse_provider_history_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        provider_history_error = _parse_provider_history_error(d.pop("providerHistoryError", UNSET))


        def _parse_provider_fetched_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                provider_fetched_at_type_0 = datetime.datetime.fromisoformat(data)



                return provider_fetched_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        provider_fetched_at = _parse_provider_fetched_at(d.pop("providerFetchedAt", UNSET))


        provider_from_cache = d.pop("providerFromCache", UNSET)

        def _parse_entries(data: object) -> list[ContractTimelineEntryDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                entries_type_0 = []
                _entries_type_0 = data
                for entries_type_0_item_data in (_entries_type_0):
                    entries_type_0_item = ContractTimelineEntryDto.from_dict(entries_type_0_item_data)



                    entries_type_0.append(entries_type_0_item)

                return entries_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ContractTimelineEntryDto] | None | Unset, data)

        entries = _parse_entries(d.pop("entries", UNSET))


        contract_timeline_result = cls(
            contract_id=contract_id,
            provider_history_included=provider_history_included,
            provider_history_error=provider_history_error,
            provider_fetched_at=provider_fetched_at,
            provider_from_cache=provider_from_cache,
            entries=entries,
        )

        return contract_timeline_result

