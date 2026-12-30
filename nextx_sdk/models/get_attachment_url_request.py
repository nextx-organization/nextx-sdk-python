from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="GetAttachmentUrlRequest")



@_attrs_define
class GetAttachmentUrlRequest:
    

    file_name: None | str
    """ Tên tệp """
    mime_type: None | str
    """ Kiểu tệp, ví dụ `image/jpeg` """
    file_size_bytes: int | Unset = UNSET
    """ Dung lượng tệp, byte """





    def to_dict(self) -> dict[str, Any]:
        file_name: None | str
        file_name = self.file_name

        mime_type: None | str
        mime_type = self.mime_type

        file_size_bytes = self.file_size_bytes


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "fileName": file_name,
            "mimeType": mime_type,
        })
        if file_size_bytes is not UNSET:
            field_dict["fileSizeBytes"] = file_size_bytes

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_file_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        file_name = _parse_file_name(d.pop("fileName"))


        def _parse_mime_type(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        mime_type = _parse_mime_type(d.pop("mimeType"))


        file_size_bytes = d.pop("fileSizeBytes", UNSET)

        get_attachment_url_request = cls(
            file_name=file_name,
            mime_type=mime_type,
            file_size_bytes=file_size_bytes,
        )

        return get_attachment_url_request

