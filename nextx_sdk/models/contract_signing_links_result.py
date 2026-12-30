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
  from ..models.contract_signing_link_dto import ContractSigningLinkDto





T = TypeVar("T", bound="ContractSigningLinksResult")



@_attrs_define
class ContractSigningLinksResult:
    

    contract_id: UUID | Unset = UNSET
    """ Id hợp đồng """
    provider_contract_id: None | str | Unset = UNSET
    """ Mã hợp đồng bên nhà cung cấp chữ ký """
    fetched_at: datetime.datetime | Unset = UNSET
    """ Thời điểm lấy dữ liệu """
    from_cache: bool | Unset = UNSET
    """ Lấy từ bản lưu tạm """
    status_field_readable: bool | Unset = UNSET
    """ Đọc được trạng thái từ nhà cung cấp """
    links: list[ContractSigningLinkDto] | None | Unset = UNSET
    """ Các liên kết """





    def to_dict(self) -> dict[str, Any]:
        from ..models.contract_signing_link_dto import ContractSigningLinkDto # noqa: PLC0415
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

        status_field_readable = self.status_field_readable

        links: list[dict[str, Any]] | None | Unset
        if isinstance(self.links, Unset):
            links = UNSET
        elif isinstance(self.links, list):
            links = []
            for links_type_0_item_data in self.links:
                links_type_0_item = links_type_0_item_data.to_dict()
                links.append(links_type_0_item)


        else:
            links = self.links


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
        if status_field_readable is not UNSET:
            field_dict["statusFieldReadable"] = status_field_readable
        if links is not UNSET:
            field_dict["links"] = links

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.contract_signing_link_dto import ContractSigningLinkDto # noqa: PLC0415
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

        status_field_readable = d.pop("statusFieldReadable", UNSET)

        def _parse_links(data: object) -> list[ContractSigningLinkDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                links_type_0 = []
                _links_type_0 = data
                for links_type_0_item_data in (_links_type_0):
                    links_type_0_item = ContractSigningLinkDto.from_dict(links_type_0_item_data)



                    links_type_0.append(links_type_0_item)

                return links_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ContractSigningLinkDto] | None | Unset, data)

        links = _parse_links(d.pop("links", UNSET))


        contract_signing_links_result = cls(
            contract_id=contract_id,
            provider_contract_id=provider_contract_id,
            fetched_at=fetched_at,
            from_cache=from_cache,
            status_field_readable=status_field_readable,
            links=links,
        )

        return contract_signing_links_result

