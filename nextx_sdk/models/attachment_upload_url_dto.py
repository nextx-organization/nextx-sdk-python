from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="AttachmentUploadUrlDto")



@_attrs_define
class AttachmentUploadUrlDto:
    

    upload_url: None | str | Unset = UNSET
    """ Đường dẫn để tải tệp lên """
    storage_key: None | str | Unset = UNSET
    """ Khoá tệp đã tải lên """
    expires_at: datetime.datetime | Unset = UNSET
    """ Hết hạn lúc """





    def to_dict(self) -> dict[str, Any]:
        upload_url: None | str | Unset
        if isinstance(self.upload_url, Unset):
            upload_url = UNSET
        else:
            upload_url = self.upload_url

        storage_key: None | str | Unset
        if isinstance(self.storage_key, Unset):
            storage_key = UNSET
        else:
            storage_key = self.storage_key

        expires_at: str | Unset = UNSET
        if not isinstance(self.expires_at, Unset):
            expires_at = self.expires_at.isoformat()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if upload_url is not UNSET:
            field_dict["uploadUrl"] = upload_url
        if storage_key is not UNSET:
            field_dict["storageKey"] = storage_key
        if expires_at is not UNSET:
            field_dict["expiresAt"] = expires_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_upload_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        upload_url = _parse_upload_url(d.pop("uploadUrl", UNSET))


        def _parse_storage_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        storage_key = _parse_storage_key(d.pop("storageKey", UNSET))


        _expires_at = d.pop("expiresAt", UNSET)
        expires_at: datetime.datetime | Unset
        if isinstance(_expires_at,  Unset):
            expires_at = UNSET
        else:
            expires_at = datetime.datetime.fromisoformat(_expires_at)




        attachment_upload_url_dto = cls(
            upload_url=upload_url,
            storage_key=storage_key,
            expires_at=expires_at,
        )

        return attachment_upload_url_dto

