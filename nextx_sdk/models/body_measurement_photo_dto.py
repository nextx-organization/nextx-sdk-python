from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="BodyMeasurementPhotoDto")



@_attrs_define
class BodyMeasurementPhotoDto:
    

    key: None | str
    """ Mã """
    url: None | str
    """ Đường dẫn """





    def to_dict(self) -> dict[str, Any]:
        key: None | str
        key = self.key

        url: None | str
        url = self.url


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "key": key,
            "url": url,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_key(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        key = _parse_key(d.pop("key"))


        def _parse_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        url = _parse_url(d.pop("url"))


        body_measurement_photo_dto = cls(
            key=key,
            url=url,
        )

        return body_measurement_photo_dto

