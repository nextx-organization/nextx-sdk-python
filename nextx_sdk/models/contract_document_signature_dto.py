from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.contract_document_signature_dto_party_side import check_contract_document_signature_dto_party_side
from ..models.contract_document_signature_dto_party_side import ContractDocumentSignatureDtoPartySide
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="ContractDocumentSignatureDto")



@_attrs_define
class ContractDocumentSignatureDto:
    

    contract_signer_id: None | Unset | UUID = UNSET
    """ Id người ký của hợp đồng """
    provider_signer_guid: None | str | Unset = UNSET
    """ Mã người ký bên nhà cung cấp chữ ký """
    signer_name: None | str | Unset = UNSET
    """ Tên người ký """
    party_side: ContractDocumentSignatureDtoPartySide | Unset = UNSET
    """ Người ký thuộc bên nào: `A`, `B`, `WITNESS` làm chứng """
    sign_order: int | None | Unset = UNSET
    """ Thứ tự ký """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    status_id: int | None | Unset = UNSET
    """ Id trạng thái """
    signed: bool | Unset = UNSET
    """ Đã ký """
    signed_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm ký """
    viewed_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm đã xem """





    def to_dict(self) -> dict[str, Any]:
        contract_signer_id: None | str | Unset
        if isinstance(self.contract_signer_id, Unset):
            contract_signer_id = UNSET
        elif isinstance(self.contract_signer_id, UUID):
            contract_signer_id = str(self.contract_signer_id)
        else:
            contract_signer_id = self.contract_signer_id

        provider_signer_guid: None | str | Unset
        if isinstance(self.provider_signer_guid, Unset):
            provider_signer_guid = UNSET
        else:
            provider_signer_guid = self.provider_signer_guid

        signer_name: None | str | Unset
        if isinstance(self.signer_name, Unset):
            signer_name = UNSET
        else:
            signer_name = self.signer_name

        party_side: str | Unset = UNSET
        if not isinstance(self.party_side, Unset):
            party_side = self.party_side


        sign_order: int | None | Unset
        if isinstance(self.sign_order, Unset):
            sign_order = UNSET
        else:
            sign_order = self.sign_order

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        status_id: int | None | Unset
        if isinstance(self.status_id, Unset):
            status_id = UNSET
        else:
            status_id = self.status_id

        signed = self.signed

        signed_at: None | str | Unset
        if isinstance(self.signed_at, Unset):
            signed_at = UNSET
        elif isinstance(self.signed_at, datetime.datetime):
            signed_at = self.signed_at.isoformat()
        else:
            signed_at = self.signed_at

        viewed_at: None | str | Unset
        if isinstance(self.viewed_at, Unset):
            viewed_at = UNSET
        elif isinstance(self.viewed_at, datetime.datetime):
            viewed_at = self.viewed_at.isoformat()
        else:
            viewed_at = self.viewed_at


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if contract_signer_id is not UNSET:
            field_dict["contractSignerId"] = contract_signer_id
        if provider_signer_guid is not UNSET:
            field_dict["providerSignerGuid"] = provider_signer_guid
        if signer_name is not UNSET:
            field_dict["signerName"] = signer_name
        if party_side is not UNSET:
            field_dict["partySide"] = party_side
        if sign_order is not UNSET:
            field_dict["signOrder"] = sign_order
        if status is not UNSET:
            field_dict["status"] = status
        if status_id is not UNSET:
            field_dict["statusId"] = status_id
        if signed is not UNSET:
            field_dict["signed"] = signed
        if signed_at is not UNSET:
            field_dict["signedAt"] = signed_at
        if viewed_at is not UNSET:
            field_dict["viewedAt"] = viewed_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_contract_signer_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                contract_signer_id_type_0 = UUID(data)



                return contract_signer_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        contract_signer_id = _parse_contract_signer_id(d.pop("contractSignerId", UNSET))


        def _parse_provider_signer_guid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        provider_signer_guid = _parse_provider_signer_guid(d.pop("providerSignerGuid", UNSET))


        def _parse_signer_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        signer_name = _parse_signer_name(d.pop("signerName", UNSET))


        _party_side = d.pop("partySide", UNSET)
        party_side: ContractDocumentSignatureDtoPartySide | Unset
        if isinstance(_party_side,  Unset):
            party_side = UNSET
        else:
            party_side = check_contract_document_signature_dto_party_side(_party_side)




        def _parse_sign_order(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        sign_order = _parse_sign_order(d.pop("signOrder", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_status_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        status_id = _parse_status_id(d.pop("statusId", UNSET))


        signed = d.pop("signed", UNSET)

        def _parse_signed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                signed_at_type_0 = datetime.datetime.fromisoformat(data)



                return signed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        signed_at = _parse_signed_at(d.pop("signedAt", UNSET))


        def _parse_viewed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                viewed_at_type_0 = datetime.datetime.fromisoformat(data)



                return viewed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        viewed_at = _parse_viewed_at(d.pop("viewedAt", UNSET))


        contract_document_signature_dto = cls(
            contract_signer_id=contract_signer_id,
            provider_signer_guid=provider_signer_guid,
            signer_name=signer_name,
            party_side=party_side,
            sign_order=sign_order,
            status=status,
            status_id=status_id,
            signed=signed,
            signed_at=signed_at,
            viewed_at=viewed_at,
        )

        return contract_document_signature_dto

