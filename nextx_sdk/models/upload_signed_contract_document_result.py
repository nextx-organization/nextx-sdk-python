from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="UploadSignedContractDocumentResult")



@_attrs_define
class UploadSignedContractDocumentResult:
    

    signed_pdf_key: None | str | Unset = UNSET
    """ Khoá tệp PDF đã ký """
    url: None | str | Unset = UNSET
    """ Đường dẫn """
    signed_at: datetime.datetime | Unset = UNSET
    """ Thời điểm ký """
    all_signed: bool | Unset = UNSET
    """ Tất cả đã ký """
    signature_count: int | Unset = UNSET
    """ Số chữ ký """
    required_signatures: int | Unset = UNSET
    """ Số chữ ký cần có """





    def to_dict(self) -> dict[str, Any]:
        signed_pdf_key: None | str | Unset
        if isinstance(self.signed_pdf_key, Unset):
            signed_pdf_key = UNSET
        else:
            signed_pdf_key = self.signed_pdf_key

        url: None | str | Unset
        if isinstance(self.url, Unset):
            url = UNSET
        else:
            url = self.url

        signed_at: str | Unset = UNSET
        if not isinstance(self.signed_at, Unset):
            signed_at = self.signed_at.isoformat()

        all_signed = self.all_signed

        signature_count = self.signature_count

        required_signatures = self.required_signatures


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if signed_pdf_key is not UNSET:
            field_dict["signedPdfKey"] = signed_pdf_key
        if url is not UNSET:
            field_dict["url"] = url
        if signed_at is not UNSET:
            field_dict["signedAt"] = signed_at
        if all_signed is not UNSET:
            field_dict["allSigned"] = all_signed
        if signature_count is not UNSET:
            field_dict["signatureCount"] = signature_count
        if required_signatures is not UNSET:
            field_dict["requiredSignatures"] = required_signatures

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_signed_pdf_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        signed_pdf_key = _parse_signed_pdf_key(d.pop("signedPdfKey", UNSET))


        def _parse_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        url = _parse_url(d.pop("url", UNSET))


        _signed_at = d.pop("signedAt", UNSET)
        signed_at: datetime.datetime | Unset
        if isinstance(_signed_at,  Unset):
            signed_at = UNSET
        else:
            signed_at = datetime.datetime.fromisoformat(_signed_at)




        all_signed = d.pop("allSigned", UNSET)

        signature_count = d.pop("signatureCount", UNSET)

        required_signatures = d.pop("requiredSignatures", UNSET)

        upload_signed_contract_document_result = cls(
            signed_pdf_key=signed_pdf_key,
            url=url,
            signed_at=signed_at,
            all_signed=all_signed,
            signature_count=signature_count,
            required_signatures=required_signatures,
        )

        return upload_signed_contract_document_result

