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
  from ..models.contract_provider_file_dto import ContractProviderFileDto





T = TypeVar("T", bound="ContractProviderFilesResult")



@_attrs_define
class ContractProviderFilesResult:
    

    contract_id: UUID | Unset = UNSET
    """ Id hợp đồng """
    provider_contract_id: None | str | Unset = UNSET
    """ Mã hợp đồng bên nhà cung cấp chữ ký """
    fetched_at: datetime.datetime | Unset = UNSET
    """ Thời điểm lấy dữ liệu """
    from_cache: bool | Unset = UNSET
    """ Lấy từ bản lưu tạm """
    files: list[ContractProviderFileDto] | None | Unset = UNSET
    """ Các tệp gửi lên """





    def to_dict(self) -> dict[str, Any]:
        from ..models.contract_provider_file_dto import ContractProviderFileDto # noqa: PLC0415
        contract_id: str | Unset = UNSET
        if not isinstance(self.contract_id, Unset):
            contract_id = str(self.contract_id)

        provider_contract_id: None | str | Unset
        if isinstance(self.provider_contract_id, Unset):
            provider_contract_id = UNSET
        else:
            provider_contract_id = self.provider_contract_id

        fetched_at: str | Unset = UNSET
        if not isinstance(self.fetched_at, Unset):
            fetched_at = self.fetched_at.isoformat()

        from_cache = self.from_cache

        files: list[dict[str, Any]] | None | Unset
        if isinstance(self.files, Unset):
            files = UNSET
        elif isinstance(self.files, list):
            files = []
            for files_type_0_item_data in self.files:
                files_type_0_item = files_type_0_item_data.to_dict()
                files.append(files_type_0_item)


        else:
            files = self.files


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if contract_id is not UNSET:
            field_dict["contractId"] = contract_id
        if provider_contract_id is not UNSET:
            field_dict["providerContractId"] = provider_contract_id
        if fetched_at is not UNSET:
            field_dict["fetchedAt"] = fetched_at
        if from_cache is not UNSET:
            field_dict["fromCache"] = from_cache
        if files is not UNSET:
            field_dict["files"] = files

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.contract_provider_file_dto import ContractProviderFileDto # noqa: PLC0415
        d = dict(src_dict)
        _contract_id = d.pop("contractId", UNSET)
        contract_id: UUID | Unset
        if isinstance(_contract_id,  Unset):
            contract_id = UNSET
        else:
            contract_id = UUID(_contract_id)




        def _parse_provider_contract_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        provider_contract_id = _parse_provider_contract_id(d.pop("providerContractId", UNSET))


        _fetched_at = d.pop("fetchedAt", UNSET)
        fetched_at: datetime.datetime | Unset
        if isinstance(_fetched_at,  Unset):
            fetched_at = UNSET
        else:
            fetched_at = datetime.datetime.fromisoformat(_fetched_at)




        from_cache = d.pop("fromCache", UNSET)

        def _parse_files(data: object) -> list[ContractProviderFileDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                files_type_0 = []
                _files_type_0 = data
                for files_type_0_item_data in (_files_type_0):
                    files_type_0_item = ContractProviderFileDto.from_dict(files_type_0_item_data)



                    files_type_0.append(files_type_0_item)

                return files_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ContractProviderFileDto] | None | Unset, data)

        files = _parse_files(d.pop("files", UNSET))


        contract_provider_files_result = cls(
            contract_id=contract_id,
            provider_contract_id=provider_contract_id,
            fetched_at=fetched_at,
            from_cache=from_cache,
            files=files,
        )

        return contract_provider_files_result

