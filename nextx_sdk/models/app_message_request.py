from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.app_message_request_type import AppMessageRequestType
from ..models.app_message_request_type import check_app_message_request_type
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="AppMessageRequest")



@_attrs_define
class AppMessageRequest:
    

    type_: AppMessageRequestType | Unset = UNSET
    """ Loại """
    content: None | str | Unset = UNSET
    """ Nội dung. Bắt buộc khi `type` là `Text` hoặc không gửi `type`. """
    storage_key: None | str | Unset = UNSET
    """ Khoá tệp đã tải lên. Bắt buộc khi `type` là `Image` hoặc `File`. """
    file_name: None | str | Unset = UNSET
    """ Tên tệp """
    file_size_bytes: int | None | Unset = UNSET
    """ Dung lượng tệp, byte """
    mime_type: None | str | Unset = UNSET
    """ Kiểu tệp, ví dụ `image/jpeg` """
    client_id: None | str | Unset = UNSET
    """ Mã tin do bên gửi tự đặt; gửi lại cùng mã thì không tạo tin mới """
    sender_name: None | str | Unset = UNSET
    """ Tên người gửi """
    allow_resolved: bool | Unset = UNSET
    """ Gửi vào hội thoại đã đóng mà không mở lại hội thoại đó """





    def to_dict(self) -> dict[str, Any]:
        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_


        content: None | str | Unset
        if isinstance(self.content, Unset):
            content = UNSET
        else:
            content = self.content

        storage_key: None | str | Unset
        if isinstance(self.storage_key, Unset):
            storage_key = UNSET
        else:
            storage_key = self.storage_key

        file_name: None | str | Unset
        if isinstance(self.file_name, Unset):
            file_name = UNSET
        else:
            file_name = self.file_name

        file_size_bytes: int | None | Unset
        if isinstance(self.file_size_bytes, Unset):
            file_size_bytes = UNSET
        else:
            file_size_bytes = self.file_size_bytes

        mime_type: None | str | Unset
        if isinstance(self.mime_type, Unset):
            mime_type = UNSET
        else:
            mime_type = self.mime_type

        client_id: None | str | Unset
        if isinstance(self.client_id, Unset):
            client_id = UNSET
        else:
            client_id = self.client_id

        sender_name: None | str | Unset
        if isinstance(self.sender_name, Unset):
            sender_name = UNSET
        else:
            sender_name = self.sender_name

        allow_resolved = self.allow_resolved


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if type_ is not UNSET:
            field_dict["type"] = type_
        if content is not UNSET:
            field_dict["content"] = content
        if storage_key is not UNSET:
            field_dict["storageKey"] = storage_key
        if file_name is not UNSET:
            field_dict["fileName"] = file_name
        if file_size_bytes is not UNSET:
            field_dict["fileSizeBytes"] = file_size_bytes
        if mime_type is not UNSET:
            field_dict["mimeType"] = mime_type
        if client_id is not UNSET:
            field_dict["clientId"] = client_id
        if sender_name is not UNSET:
            field_dict["senderName"] = sender_name
        if allow_resolved is not UNSET:
            field_dict["allowResolved"] = allow_resolved

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _type_ = d.pop("type", UNSET)
        type_: AppMessageRequestType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = check_app_message_request_type(_type_)




        def _parse_content(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        content = _parse_content(d.pop("content", UNSET))


        def _parse_storage_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        storage_key = _parse_storage_key(d.pop("storageKey", UNSET))


        def _parse_file_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        file_name = _parse_file_name(d.pop("fileName", UNSET))


        def _parse_file_size_bytes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        file_size_bytes = _parse_file_size_bytes(d.pop("fileSizeBytes", UNSET))


        def _parse_mime_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mime_type = _parse_mime_type(d.pop("mimeType", UNSET))


        def _parse_client_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        client_id = _parse_client_id(d.pop("clientId", UNSET))


        def _parse_sender_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sender_name = _parse_sender_name(d.pop("senderName", UNSET))


        allow_resolved = d.pop("allowResolved", UNSET)

        app_message_request = cls(
            type_=type_,
            content=content,
            storage_key=storage_key,
            file_name=file_name,
            file_size_bytes=file_size_bytes,
            mime_type=mime_type,
            client_id=client_id,
            sender_name=sender_name,
            allow_resolved=allow_resolved,
        )

        return app_message_request

