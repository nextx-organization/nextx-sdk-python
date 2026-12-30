from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="AttachContractDocumentResult")



@_attrs_define
class AttachContractDocumentResult:
    

    pdf_key: None | str | Unset = UNSET
    """ Khoá tệp PDF """
    preview_url: None | str | Unset = UNSET
    """ Đường dẫn xem trước """





    def to_dict(self) -> dict[str, Any]:
        pdf_key: None | str | Unset
        if isinstance(self.pdf_key, Unset):
            pdf_key = UNSET
        else:
            pdf_key = self.pdf_key

        preview_url: None | str | Unset
        if isinstance(self.preview_url, Unset):
            preview_url = UNSET
        else:
            preview_url = self.preview_url


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if pdf_key is not UNSET:
            field_dict["pdfKey"] = pdf_key
        if preview_url is not UNSET:
            field_dict["previewUrl"] = preview_url

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_pdf_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pdf_key = _parse_pdf_key(d.pop("pdfKey", UNSET))


        def _parse_preview_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        preview_url = _parse_preview_url(d.pop("previewUrl", UNSET))


        attach_contract_document_result = cls(
            pdf_key=pdf_key,
            preview_url=preview_url,
        )

        return attach_contract_document_result

