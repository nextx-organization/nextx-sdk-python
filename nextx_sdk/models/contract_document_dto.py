from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.contract_document_signature_dto import ContractDocumentSignatureDto





T = TypeVar("T", bound="ContractDocumentDto")



@_attrs_define
class ContractDocumentDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    order_index: int | Unset = UNSET
    """ Thứ tự """
    file_name: None | str | Unset = UNSET
    """ Tên tệp """
    pdf_sha_256: None | str | Unset = UNSET
    """ Mã kiểm tra SHA-256 của PDF """
    provider_text_guid: None | str | Unset = UNSET
    """ Mã tệp bên nhà cung cấp chữ ký """
    page_count: int | None | Unset = UNSET
    """ Số trang """
    has_signed_pdf: bool | Unset = UNSET
    """ Đã có bản PDF ký """
    signatures: list[ContractDocumentSignatureDto] | None | Unset = UNSET
    """ Các chữ ký """





    def to_dict(self) -> dict[str, Any]:
        from ..models.contract_document_signature_dto import ContractDocumentSignatureDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        order_index = self.order_index

        file_name: None | str | Unset
        if isinstance(self.file_name, Unset):
            file_name = UNSET
        else:
            file_name = self.file_name

        pdf_sha_256: None | str | Unset
        if isinstance(self.pdf_sha_256, Unset):
            pdf_sha_256 = UNSET
        else:
            pdf_sha_256 = self.pdf_sha_256

        provider_text_guid: None | str | Unset
        if isinstance(self.provider_text_guid, Unset):
            provider_text_guid = UNSET
        else:
            provider_text_guid = self.provider_text_guid

        page_count: int | None | Unset
        if isinstance(self.page_count, Unset):
            page_count = UNSET
        else:
            page_count = self.page_count

        has_signed_pdf = self.has_signed_pdf

        signatures: list[dict[str, Any]] | None | Unset
        if isinstance(self.signatures, Unset):
            signatures = UNSET
        elif isinstance(self.signatures, list):
            signatures = []
            for signatures_type_0_item_data in self.signatures:
                signatures_type_0_item = signatures_type_0_item_data.to_dict()
                signatures.append(signatures_type_0_item)


        else:
            signatures = self.signatures


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if order_index is not UNSET:
            field_dict["orderIndex"] = order_index
        if file_name is not UNSET:
            field_dict["fileName"] = file_name
        if pdf_sha_256 is not UNSET:
            field_dict["pdfSha256"] = pdf_sha_256
        if provider_text_guid is not UNSET:
            field_dict["providerTextGuid"] = provider_text_guid
        if page_count is not UNSET:
            field_dict["pageCount"] = page_count
        if has_signed_pdf is not UNSET:
            field_dict["hasSignedPdf"] = has_signed_pdf
        if signatures is not UNSET:
            field_dict["signatures"] = signatures

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.contract_document_signature_dto import ContractDocumentSignatureDto # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        order_index = d.pop("orderIndex", UNSET)

        def _parse_file_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        file_name = _parse_file_name(d.pop("fileName", UNSET))


        def _parse_pdf_sha_256(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pdf_sha_256 = _parse_pdf_sha_256(d.pop("pdfSha256", UNSET))


        def _parse_provider_text_guid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        provider_text_guid = _parse_provider_text_guid(d.pop("providerTextGuid", UNSET))


        def _parse_page_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        page_count = _parse_page_count(d.pop("pageCount", UNSET))


        has_signed_pdf = d.pop("hasSignedPdf", UNSET)

        def _parse_signatures(data: object) -> list[ContractDocumentSignatureDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                signatures_type_0 = []
                _signatures_type_0 = data
                for signatures_type_0_item_data in (_signatures_type_0):
                    signatures_type_0_item = ContractDocumentSignatureDto.from_dict(signatures_type_0_item_data)



                    signatures_type_0.append(signatures_type_0_item)

                return signatures_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ContractDocumentSignatureDto] | None | Unset, data)

        signatures = _parse_signatures(d.pop("signatures", UNSET))


        contract_document_dto = cls(
            id=id,
            order_index=order_index,
            file_name=file_name,
            pdf_sha_256=pdf_sha_256,
            provider_text_guid=provider_text_guid,
            page_count=page_count,
            has_signed_pdf=has_signed_pdf,
            signatures=signatures,
        )

        return contract_document_dto

