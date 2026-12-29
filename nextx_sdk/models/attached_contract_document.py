from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="AttachedContractDocument")



@_attrs_define
class AttachedContractDocument:
    

    document_id: UUID | Unset = UNSET
    """ Id tệp """
    file_name: None | str | Unset = UNSET
    """ Tên tệp """
    order_index: int | Unset = UNSET
    """ Thứ tự """
    pdf_key: None | str | Unset = UNSET
    """ Khoá tệp PDF """
    sha256: None | str | Unset = UNSET
    """ Mã kiểm tra SHA-256 của tệp """
    preview_url: None | str | Unset = UNSET
    """ Đường dẫn xem trước """





    def to_dict(self) -> dict[str, Any]:
        document_id: str | Unset = UNSET
        if not isinstance(self.document_id, Unset):
            document_id = str(self.document_id)

        file_name: None | str | Unset
        if isinstance(self.file_name, Unset):
            file_name = UNSET
        else:
            file_name = self.file_name

        order_index = self.order_index

        pdf_key: None | str | Unset
        if isinstance(self.pdf_key, Unset):
            pdf_key = UNSET
        else:
            pdf_key = self.pdf_key

        sha256: None | str | Unset
        if isinstance(self.sha256, Unset):
            sha256 = UNSET
        else:
            sha256 = self.sha256

        preview_url: None | str | Unset
        if isinstance(self.preview_url, Unset):
            preview_url = UNSET
        else:
            preview_url = self.preview_url


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if document_id is not UNSET:
            field_dict["documentId"] = document_id
        if file_name is not UNSET:
            field_dict["fileName"] = file_name
        if order_index is not UNSET:
            field_dict["orderIndex"] = order_index
        if pdf_key is not UNSET:
            field_dict["pdfKey"] = pdf_key
        if sha256 is not UNSET:
            field_dict["sha256"] = sha256
        if preview_url is not UNSET:
            field_dict["previewUrl"] = preview_url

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


        order_index = d.pop("orderIndex", UNSET)

        def _parse_pdf_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pdf_key = _parse_pdf_key(d.pop("pdfKey", UNSET))


        def _parse_sha256(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sha256 = _parse_sha256(d.pop("sha256", UNSET))


        def _parse_preview_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        preview_url = _parse_preview_url(d.pop("previewUrl", UNSET))


        attached_contract_document = cls(
            document_id=document_id,
            file_name=file_name,
            order_index=order_index,
            pdf_key=pdf_key,
            sha256=sha256,
            preview_url=preview_url,
        )

        return attached_contract_document

