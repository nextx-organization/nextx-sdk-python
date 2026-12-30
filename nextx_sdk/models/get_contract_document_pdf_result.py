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






T = TypeVar("T", bound="GetContractDocumentPdfResult")



@_attrs_define
class GetContractDocumentPdfResult:
    

    document_id: UUID | Unset = UNSET
    """ Id tệp """
    file_name: None | str | Unset = UNSET
    """ Tên tệp """
    presigned_url: None | str | Unset = UNSET
    """ Đường dẫn tải tệp, có thời hạn """
    expires_at: datetime.datetime | Unset = UNSET
    """ Hết hạn lúc """
    is_signed: bool | Unset = UNSET
    """ Đã ký """





    def to_dict(self) -> dict[str, Any]:
        document_id: str | Unset = UNSET
        if not isinstance(self.document_id, Unset):
            document_id = str(self.document_id)

        file_name: None | str | Unset
        if isinstance(self.file_name, Unset):
            file_name = UNSET
        else:
            file_name = self.file_name

        presigned_url: None | str | Unset
        if isinstance(self.presigned_url, Unset):
            presigned_url = UNSET
        else:
            presigned_url = self.presigned_url

        expires_at: str | Unset = UNSET
        if not isinstance(self.expires_at, Unset):
            expires_at = self.expires_at.isoformat()

        is_signed = self.is_signed


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if document_id is not UNSET:
            field_dict["documentId"] = document_id
        if file_name is not UNSET:
            field_dict["fileName"] = file_name
        if presigned_url is not UNSET:
            field_dict["presignedUrl"] = presigned_url
        if expires_at is not UNSET:
            field_dict["expiresAt"] = expires_at
        if is_signed is not UNSET:
            field_dict["isSigned"] = is_signed

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _document_id = d.pop("documentId", UNSET)
        document_id: UUID | Unset
        if isinstance(_document_id,  Unset):
            document_id = UNSET
        else:
            document_id = UUID(_document_id)




        def _parse_file_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        file_name = _parse_file_name(d.pop("fileName", UNSET))


        def _parse_presigned_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        presigned_url = _parse_presigned_url(d.pop("presignedUrl", UNSET))


        _expires_at = d.pop("expiresAt", UNSET)
        expires_at: datetime.datetime | Unset
        if isinstance(_expires_at,  Unset):
            expires_at = UNSET
        else:
            expires_at = datetime.datetime.fromisoformat(_expires_at)




        is_signed = d.pop("isSigned", UNSET)

        get_contract_document_pdf_result = cls(
            document_id=document_id,
            file_name=file_name,
            presigned_url=presigned_url,
            expires_at=expires_at,
            is_signed=is_signed,
        )

        return get_contract_document_pdf_result

